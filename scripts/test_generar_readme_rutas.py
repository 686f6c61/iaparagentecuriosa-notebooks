from pathlib import Path
import tempfile
import unittest

from generar_readme import facsimiles_autonomos, rutas, rutas_todas, RAIZ, LIBRO


class RutasAutonomas(unittest.TestCase):
    def test_todos_los_cuadernos_existentes_en_un_solo_recorrido(self):
        todas = rutas_todas()
        autonomos = facsimiles_autonomos(RAIZ, todas, LIBRO)
        self.assertIn("Facsímil 17", autonomos)
        legados = set(rutas())
        independientes = {p for p in todas if p.relative_to(RAIZ).parts[0] in autonomos}
        self.assertFalse(legados & independientes)
        self.assertEqual(legados | independientes, set(todas))

    def test_futuro_fascimile_sin_cobertura_no_se_omite(self):
        with tempfile.TemporaryDirectory() as temp:
            raiz = Path(temp)
            facs = raiz / "Facsímil 18"
            facs.mkdir()
            notebook = facs / "01-prueba.ipynb"
            notebook.write_text("{}")
            scripts = raiz / "scripts"
            scripts.mkdir()
            with self.assertRaisesRegex(ValueError, "comprobador o manifiesto"):
                facsimiles_autonomos(raiz, [notebook], {})
            (scripts / "comprobar_f18.py").write_text("")
            manifest = scripts / "f18-manifest.json"
            manifest.write_text("{}")
            with self.assertRaisesRegex(ValueError, "exactamente"):
                facsimiles_autonomos(raiz, [notebook], {})
            manifest.write_text('{"01-prueba.ipynb": {}}')
            with self.assertRaisesRegex(ValueError, "job"):
                facsimiles_autonomos(raiz, [notebook], {})
            workflow = raiz / ".github/workflows/cuadernos.yml"
            workflow.parent.mkdir(parents=True)
            workflow.write_text("jobs:\n  facsimil-18:\n    steps:\n      - run: python scripts/comprobar_f18.py --ejecutar\n")
            self.assertEqual(facsimiles_autonomos(raiz, [notebook], {}), {"Facsímil 18"})


class CatalogoCompleto(unittest.TestCase):
    def crear_futuro(self, raiz):
        import base64
        import hashlib
        import io
        import json
        import zipfile
        f = raiz / "Facsímil 20"
        f.mkdir()
        (raiz / "scripts").mkdir()
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("requirements.txt", "numpy==2.5.5\n")
        kit = buf.getvalue()
        nb = {"cells": [
            {"cell_type": "markdown", "source": "# Aprender con un control\n\n"
             "**Facsímil 20 · Futuro — capítulo 1**\n\n¿Qué contrasta el control?\n\n"
             "https://iaparagentecuriosa.com/fasciculo-20/#capitulo-01"},
            {"cell_type": "code", "source": "encoded = " + repr(base64.b64encode(kit).decode())},
            {"cell_type": "markdown", "source": "## 5. Interpretar la evidencia\n\nComparar el control."},
            {"cell_type": "code", "source": "['make', 'validate']; ['make', 'score']; ['make', 'test']"},
        ]}
        p = f / "01-prueba.ipynb"
        p.write_text(json.dumps(nb), encoding="utf-8")
        manifest = {"01-prueba.ipynb": {"notebook_sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                    "kit_sha256": hashlib.sha256(kit).hexdigest(), "cells": 4}}
        (raiz / "scripts/f20-manifest.json").write_text(json.dumps(manifest))
        (raiz / "scripts/comprobar_f20.py").touch()
        wf = raiz / ".github/workflows/cuadernos.yml"
        wf.parent.mkdir(parents=True)
        wf.write_text("jobs:\n  facsimil-20:\n    steps:\n      - run: python scripts/comprobar_f20.py --ejecutar\n")
        return p

    def test_descubrimiento_futuro_en_las_tres_piezas(self):
        from unittest.mock import patch
        import generar_readme as g
        import generar_tabla
        import generar_guia_laboratorios
        with tempfile.TemporaryDirectory() as temp:
            r = Path(temp)
            self.crear_futuro(r)
            inventario = g.inventario(r, libro={}, ajustes={})
            docs, libro = inventario
            self.assertEqual(g.resumen(docs, libro), (1, 1, 1, 1))
            self.assertEqual(docs[0]["paquetes"], ["numpy==2.5.5"])
            self.assertTrue(docs[0]["fases"])
            self.assertEqual(libro["Facsímil 20"]["capitulos"], ["Aprender con un control"])
            fixture = {"Facsímil 20/01-prueba.ipynb": {"caption": "Control", "image": "docs/img/autonomos/f20/01-prueba.webp",
                       "thumbnail": "docs/img/autonomos/f20/min/01-prueba.webp"}}
            (r / "scripts/previsualizaciones-manifest.json").write_text(__import__("json").dumps(fixture))
            with patch.object(g, "inventario", return_value=inventario), patch.object(g, "RAIZ", r):
                self.assertIn("Facs%C3%ADmil%2020/01-prueba.ipynb", "\n".join(g.indice()))
                self.assertIn("Facsímil 20", generar_tabla.tabla())
                self.assertIn("Comparar el control.", generar_guia_laboratorios.guia())

    def test_no_omite_kit_corrompido_o_cuaderno_alterado(self):
        import generar_readme as g
        import json
        import hashlib
        with tempfile.TemporaryDirectory() as temp:
            r = Path(temp)
            p = self.crear_futuro(r)
            p.write_text(p.read_text() + "\n")
            with self.assertRaisesRegex(ValueError, "manifiesto"):
                g.inventario(r, libro={}, ajustes={})
            m = r / "scripts/f20-manifest.json"
            d = json.loads(m.read_text())
            d[p.name]["notebook_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()
            d[p.name]["kit_sha256"] = "0"*64
            m.write_text(json.dumps(d))
            with self.assertRaisesRegex(ValueError, "huella"):
                g.inventario(r, libro={}, ajustes={})

    def test_catalogo_cubre_archivos_y_enlaces_reales(self):
        import generar_readme as g
        import generar_tabla
        import generar_guia_laboratorios
        from urllib.parse import quote
        cuadernos, biblioteca = g.inventario()
        self.assertEqual({d["ruta"] for d in cuadernos},
                         {p.relative_to(RAIZ).as_posix() for p in g.rutas_todas()})
        readme = g.README.read_text()
        tabla = generar_tabla.TABLA.read_text()
        guia = generar_guia_laboratorios.GUIA.read_text()
        for d in cuadernos:
            rel = quote(d["ruta"], safe="/")
            self.assertEqual(readme.count(g.enlace_colab(d["ruta"]) + ")"), 1)
            self.assertEqual(readme.count(f"https://raw.githubusercontent.com/{g.REPO}/main/{rel})"), 1)
            self.assertIn("../" + rel, tabla)
            if d["autonomo"]:
                self.assertIn("../" + rel, guia)
        self.assertFalse(g.problemas())
        self.assertFalse(generar_tabla.problemas())
        self.assertFalse(generar_guia_laboratorios.problemas())

    def test_no_omite_manifiesto_sin_sus_cuadernos(self):
        import generar_readme as g
        with tempfile.TemporaryDirectory() as temp:
            r = Path(temp)
            p = self.crear_futuro(r)
            p.unlink()
            with self.assertRaisesRegex(ValueError, "manifiestos sin cuadernos"):
                g.inventario(r, libro={}, ajustes={})

    def test_ignora_entorno_virtual_y_checkpoints(self):
        import generar_readme as g
        with tempfile.TemporaryDirectory() as temp:
            r = Path(temp)
            p = self.crear_futuro(r)
            for nombre in [".venv", "venv", ".ipynb_checkpoints"]:
                (r / nombre).mkdir()
                (r / nombre / "basura.ipynb").write_text("{}")
            self.assertEqual(g.rutas_todas(r), [p])


if __name__ == "__main__":
    unittest.main()
