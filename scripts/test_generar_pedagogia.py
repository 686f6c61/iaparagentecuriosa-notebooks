"""Pruebas negativas del contrato mínimo; no sustituye Run All."""
import copy
import json
from pathlib import Path
import unittest
from comprobar_pedagogia import inspect

ROOT=Path(__file__).resolve().parents[1]
class PedagogyTest(unittest.TestCase):
    def setUp(self):
        self.nb=json.loads((ROOT/'Facsímil 20/01-predecir-intervenir.ipynb').read_bytes())

    def test_reference(self):
        self.assertGreater(inspect(self.nb,True)['words'],1000)

    def test_missing_practice(self):
        nb=copy.deepcopy(self.nb)
        nb['cells']=[c for c in nb['cells'] if not (c['cell_type']=='code' and ''.join(c['source']).startswith('# @title ') and 'practica(r' in ''.join(c['source']))]
        with self.assertRaisesRegex(AssertionError,'práctica editable'):
            inspect(nb,True)

    def test_interactive_input_rejected(self):
        nb=copy.deepcopy(self.nb)
        cell=next(c for c in nb['cells'] if c['cell_type']=='code' and 'def run_visible' in ''.join(c['source']))
        cell['source'].append('\ninput("bloquearía Run All")\n')
        with self.assertRaisesRegex(AssertionError,'input interactivo'):
            inspect(nb,True)

    def test_embedded_python_syntax(self):
        nb=copy.deepcopy(self.nb)
        cell=next(c for c in nb['cells'] if c['cell_type']=='code' and ''.join(c['source']).startswith('# @title ') and 'practica(r' in ''.join(c['source']))
        cell['source']=['# @title prueba\n','practica(r"""\n','x =\n','""")']
        with self.assertRaises(SyntaxError):
            inspect(nb,True)

    def test_ensurepip_bootstrap_rejected(self):
        nb=copy.deepcopy(self.nb)
        c=next(c for c in nb['cells'] if c['cell_type']=='code' and 'venv.EnvBuilder' in ''.join(c['source']))
        c['source']=[line.replace('with_pip=False','with_pip=True') for line in c['source']]
        with self.assertRaisesRegex(AssertionError,'ensurepip'):
            inspect(nb,True)

    def test_catalogue_path_identity_rejected(self):
        nb=copy.deepcopy(self.nb)
        c=next(c for c in nb['cells'] if c['cell_type']=='code')
        c['source']=[line.replace("/'c01-predecir-intervenir'", "/'otro-capitulo'") for line in c['source']]
        with self.assertRaisesRegex(AssertionError,'carpeta interna'):
            inspect(nb,True)

    def test_stored_output_rejected(self):
        nb=copy.deepcopy(self.nb)
        c=next(c for c in nb['cells'] if c['cell_type']=='code')
        c['execution_count']=1
        with self.assertRaisesRegex(AssertionError,'salidas guardadas'):
            inspect(nb,True)

if __name__=='__main__':unittest.main()
