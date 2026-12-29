#!/usr/bin/env python3
"""Contrato pedagógico mínimo y diagnóstico de contenido; no reemplaza revisión humana.

El criterio de longitud es un umbral de alarma muy inferior a los cuadernos
actuales. No demuestra calidad por sí solo: además se comprueban objetivos,
retos, interpretación, ejercicio de código realmente editable y sintaxis.
"""
import ast
import json
import re
from pathlib import Path
import argparse

ROOT=Path(__file__).resolve().parents[1]
def inspect(nb,autonomous):
    cells=nb['cells']
    md=[''.join(c['source']) for c in cells if c['cell_type']=='markdown']
    code=[''.join(c['source']) for c in cells if c['cell_type']=='code']
    text='\n'.join(md)
    # No contar el Base64, ni el código Python ni los fences de documentación.
    words=len(re.findall(r"\b[^\W\d_][\wáéíóúñü-]*\b",re.sub(r'\x60\x60\x60[\s\S]*?\x60\x60\x60','',text)))
    assert words>=1000, f'solo {words} palabras de explicación'
    assert len(set(c['id'] for c in cells))==len(cells),'IDs repetidos'
    assert all(c.get('execution_count') is None and not c.get('outputs') for c in cells if c['cell_type']=='code'),'salidas guardadas'
    trees=[ast.parse(s) for s in code]
    # Rechazar gestión de paquetes también en los legados. El payload ZIP es
    # literal y los scripts de práctica se verifican por AST aparte.
    for source,tree in zip(code,trees):
        imports=[x.name for n in ast.walk(tree) if isinstance(n,ast.Import) for x in n.names]+[(n.module or '') for n in ast.walk(tree) if isinstance(n,ast.ImportFrom)]
        assert not any(x.split('.')[0] in ('pip','venv','ensurepip') for x in imports),'instalador importado'
        assert 'venv.EnvBuilder' not in source and 'ensurepip' not in source, 'instalación o venv en Run All'
        assert not re.search(r"(?i)['\"](?:pip(?:3)?|apt(?:-get)?|conda|ensurepip|venv)['\"]\s*,?\s*['\"](?:install|create|update|upgrade)['\"]",source),'instalación de paquetes en Run All'
    assert any('display(' in s or 'plt.show(' in s for s in code),'sin visualización visible'
    assert not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='input' for t in trees for n in ast.walk(t)),'input interactivo en Run All'
    assert re.search(r'(?i)errores comunes|límite|limitación',text),'sin límites'
    if autonomous:
        for heading in ('## Objetivo del taller y predicción previa','## Práctica guiada:','### Interpretar y extender el contraste','## Tu entrega'):
            assert heading in text,f'falta {heading}'
        practice=[s for s in code if s.startswith('# @title ') and 'practica(r"""' in s]
        assert practice,'al menos una práctica editable por cuaderno; no un volcado de README'
        for s in practice:
            tree=ast.parse(s);call=next(n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='practica')
            compile(ast.literal_eval(call.args[0]),'<práctica>','exec')
            assert len(ast.literal_eval(call.args[0]).splitlines())>=3
        first=next(c for c in cells if c['cell_type']=='code')
        assert first.get('metadata',{}).get('cellView')=='form','ZIP abierto en pantalla'
        chapter=re.search(r'capítulo (\d+)',md[0],re.I)
        assert chapter,'falta identidad del capítulo'
        canonical=f"c{int(chapter.group(1)):02d}-"
        root_assignment=next(n for n in ast.parse(''.join(first['source'])).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='kit')
        assert isinstance(root_assignment.value,ast.BinOp) and isinstance(root_assignment.value.op,ast.Div) and isinstance(root_assignment.value.right,ast.Constant) and str(root_assignment.value.right.value).startswith(canonical),'el ZIP debe extraerse en carpeta interna canónica de capítulo'

        assert any('def run_visible' in s for s in code),'salida de subprocess no capturada'
        assert sum('python_lab = sys.executable' in s for s in code)==1,'el laboratorio debe usar Python preinstalado'
        assert all('venv.EnvBuilder' not in s and 'ensurepip' not in s for s in code),'Run All no debe crear entornos ni ejecutar ensurepip'
        assert any('display(SVG(data=svg_capitulo))' in s or 'for p in figs:' in s for s in code),'faltan las figuras del capítulo' # Si el kit ya las muestra, no duplicarlas

    else:
        for heading in ('### Qué vas a aprender','### Prerrequisitos','Pruébalo tú','Errores comunes','Qué te llevas'):
            if heading=='Pruébalo tú':
                assert any(x in text for x in ('Pruébalo tú','Ahora rómpelo tú')),'sin práctica'
            else:assert heading in text,f'falta {heading}'
    return {'words':words,'markdown_cells':len(md),'code_cells':len(code)}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report',type=Path)
    args=parser.parse_args()
    paths=[ROOT/'00-antes-de-empezar.ipynb']+sorted(ROOT.glob('Facsímil */*.ipynb'))
    rows={};errors=[]
    for p in paths:
        rel=p.relative_to(ROOT).as_posix()
        autonomous=p.parent!=ROOT and int(p.parent.name[-2:])>=13
        try:rows[rel]=inspect(json.loads(p.read_bytes()),autonomous)
        except Exception as e:errors.append(f'{rel}: {e}')
    if args.report:args.report.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
    print(f'{len(rows)}/{len(paths)} cuadernos con contrato pedagógico mínimo')
    if errors:raise SystemExit('\n'.join(errors))
if __name__=='__main__':main()
