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

    def test_install_rejected(self):
        nb=copy.deepcopy(self.nb)
        c=next(c for c in nb['cells'] if c['cell_type']=='code' and 'python_lab = sys.executable' in ''.join(c['source']))
        c['source'].append("\nsubprocess.run([sys.executable,'-m','pip','install','anything'],check=True)\n")
        with self.assertRaisesRegex(AssertionError,'instalación'):
            inspect(nb,True)

    def test_venv_rejected(self):
        nb=copy.deepcopy(self.nb)
        c=next(c for c in nb['cells'] if c['cell_type']=='code' and 'python_lab = sys.executable' in ''.join(c['source']))
        c['source'].append("\nvenv.EnvBuilder(with_pip=False).create('un_env')\n")
        with self.assertRaisesRegex(AssertionError,'venv'):
            inspect(nb,True)

    def test_runtime_guard(self):
        from no_install_guard import prohibited
        self.assertTrue(prohibited(['/path/python','-m','pip','install','numpy']))
        self.assertTrue(prohibited('apt-get install something'))
        self.assertTrue(prohibited('python -m venv env'))
        self.assertFalse(prohibited(['make','run','PYTHON=/path/python']))
        self.assertFalse(prohibited(['/path/python','-B','ops/run.py']))

    def test_runtime_guard_records_caught_attempts(self):
        import os, subprocess, sys, tempfile
        from no_install_guard import prepare
        with tempfile.TemporaryDirectory() as td:
            folder=Path(td)/'guard';bin=prepare(folder);log=folder/'attempts.log';log.touch()
            env=dict(os.environ,PYTHONPATH=str(folder),PATH=str(bin)+os.pathsep+os.environ.get('PATH',''),COLAB_GUARD_LOG=str(log))
            child="""import subprocess,sys,venv
for op in (lambda: subprocess.run([sys.executable,'-m','pip','--version']),lambda: venv.EnvBuilder().create('forbidden')):
    try: op()
    except AssertionError: pass
    else: raise AssertionError('guard failed')
"""
            subprocess.run([sys.executable,'-c',child],env=env,check=True)
            attempts=log.read_text().splitlines();self.assertEqual(len(attempts),2)
            self.assertIn('-m pip',attempts[0]);self.assertEqual(attempts[1],'venv.EnvBuilder.create')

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
