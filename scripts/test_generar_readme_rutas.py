from pathlib import Path
import tempfile
import unittest

from generar_readme import facsimiles_autonomos, rutas, RAIZ, LIBRO


class RutasAutonomas(unittest.TestCase):
    def test_todos_los_cuadernos_existentes_en_un_solo_recorrido(self):
        todas = sorted(p for p in RAIZ.rglob("*.ipynb")
                       if not any(c.startswith(".") for c in p.relative_to(RAIZ).parts[:-1]))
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


if __name__ == "__main__":
    unittest.main()
