#!/usr/bin/env python3
"""Ejecuta cada cuaderno completo desde un kernel nuevo (equivalente local a Run all).

Los trabajos de CI instalan las dependencias CPU fijadas antes de llamar a
este comprobador. La ejecución bloquea todo gestor de paquetes, venv y ensurepip; comprueba el inventario del kernel antes y después. No necesita cuenta de Colab ni credenciales. --python permite
usar un intérprete distinto del controlador nbclient; ese Python debe tener
ipykernel instalado. El cuaderno publicado siempre conserva celdas limpias.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import base64
import json
import os
from pathlib import Path
import tempfile
import time
import traceback
import sys
import shutil
import re
from no_install_guard import prepare, WATCH, AFTER

import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager
from jupyter_client.kernelspec import KernelSpecManager

ROOT=Path(__file__).resolve().parents[1]

def run(args):
    path,python,timeout,repeat_practice,figures_dir=args
    t=time.monotonic()
    raw=path.read_bytes();notebook_sha=hashlib.sha256(raw).hexdigest()
    nb=nbformat.reads(raw.decode("utf-8"),as_version=4)
    nb.cells.insert(0,nbformat.v4.new_code_cell(WATCH,id='fixture-no-install'))
    nb.cells.append(nbformat.v4.new_code_cell(AFTER,id='fixture-host-intact'))
    if repeat_practice:
        # Prueba separada: vuelve a ejecutar las celdas que el alumno tocará
        # en el MISMO kernel, al terminar Run All. No modifica el .ipynb.
        extras=[c for c in nb.cells if c.cell_type=='code' and
                ('plot_dir=practica(r' in c.source or
                 (c.source.startswith('# @title ') and 'practica(r' in c.source))]
        for i,c in enumerate(extras):
            new=nbformat.v4.new_code_cell(c.source,id=f'repeat-{i}')
            nb.cells.append(new)
    problems=[]; warnings=[]; outputs=0; figures=0; executed=0
    with tempfile.TemporaryDirectory(prefix='run-all-',dir='/tmp' if os.name!='nt' else None) as td:
        tmp=Path(td)
        spec=tmp/'kernels'/'lab'
        spec.mkdir(parents=True)
        (spec/'kernel.json').write_text(json.dumps({'argv':[python,'-m','ipykernel_launcher','-f','{connection_file}'],'display_name':'Python CPU verificado','language':'python'}))
        km=KernelManager(kernel_name='lab', transport='ipc' if os.name!='nt' else 'tcp',
                         ip=str(tmp/'jupyter') if os.name!='nt' else '127.0.0.1',
                         connection_file=str(tmp/'connection.json'),kernel_spec_manager=KernelSpecManager(kernel_dirs=[str(tmp/'kernels')],ensure_native_kernel=False))
        # No se heredan tokens/proxies/perfiles de un usuario.
        env={k:os.environ[k] for k in ('PATH','LANG','LC_ALL','SYSTEMROOT','WINDIR','SSL_CERT_FILE','SSL_CERT_DIR') if k in os.environ}
        home=tmp/'home';home.mkdir()
        # Tiktoken requiere el vocabulario oficial de cl100k_base para F04.01.
        # Si se preparó explícitamente antes del run, este directorio es la única
        # caché compartida. Las otras cachés quedan vacías.
        if os.environ.get('TIKTOKEN_CACHE_DIR'):
            env['TIKTOKEN_CACHE_DIR']=os.environ['TIKTOKEN_CACHE_DIR']
        env.update(HOME=str(home),TMPDIR=str(tmp),TEMP=str(tmp),TMP=str(tmp),XDG_CACHE_HOME=str(home/'cache'),
                   MPLCONFIGDIR=str(home/'matplotlib'),PYTHONNOUSERSITE='1',
                   PIP_DISABLE_PIP_VERSION_CHECK='1',HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',
                   OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',
                   PYDEVD_DISABLE_FILE_VALIDATION='1',PYTHONDONTWRITEBYTECODE='1')
        # Caché opcional únicamente de índices de tipografías del sistema. Evita
        # repetir el escaneo de cientos de fuentes, sin compartir datos/modelos.
        if os.environ.get('MPL_FONT_CACHE_DIR'):
            mpl=home/'matplotlib';mpl.mkdir()
            for cache in Path(os.environ['MPL_FONT_CACHE_DIR']).glob('fontlist-v*.json'):
                shutil.copyfile(cache,mpl/cache.name)
        guard_path=tmp/'guard';guard_bin=prepare(guard_path)
        guard_log=guard_path/'attempts.log';guard_log.touch()
        env.update(PIP_NO_INDEX='1',PATH=str(guard_bin)+os.pathsep+env.get('PATH',''),PYTHONPATH=str(guard_path),COLAB_GUARD_LOG=str(guard_log))
        client=NotebookClient(nb,km=km,timeout=timeout,allow_errors=False,
                              resources={'metadata':{'path':td}})
        try:
            client.execute(env=env)
        except Exception as e:
            problems.append(''.join(traceback.format_exception(e))[-12000:])
        finally:
            # KernelManager passed by caller: clean up even on exceptions.
            if km.has_kernel:
                km.shutdown_kernel(now=True)
        attempts=guard_log.read_text().splitlines()
        if attempts:problems.append('intentos de gestión de paquetes: '+repr(attempts))
        for i,c in enumerate(nb.cells):
            if c.cell_type!='code':continue
            if c.id.startswith('fixture-'):
                if c.execution_count is None:problems.append('guardia de runtime no completada')
                continue
            if c.execution_count is not None:executed+=1
            for o in c.get('outputs',[]):
                outputs+=1
                if o.output_type=='error':problems.append(f'celda {i}: {o.ename}: {o.evalue}')
                if o.output_type=='execute_result' and str(o.get('data',{}).get('text/plain','')).startswith('CompletedProcess('):
                    problems.append(f'celda {i}: salida subprocess duplicada')
                if o.output_type in ('display_data','execute_result'):
                    for mime,payload in o.get('data',{}).items():
                        if mime not in ('image/png','image/svg+xml','image/jpeg'):continue
                        figures+=1
                        if figures_dir:
                            directory=Path(figures_dir)/path.parent.name/path.stem;directory.mkdir(parents=True,exist_ok=True)
                            ext={'image/png':'.png','image/svg+xml':'.svg','image/jpeg':'.jpg'}[mime]
                            raw=payload.encode('utf-8') if mime=='image/svg+xml' else base64.b64decode(payload)
                            (directory/f'{figures:02d}{ext}').write_bytes(raw)
                if o.output_type=='stream' and o.name=='stderr':
                    warnings.extend(f'celda {i}: {x}' for x in re.findall(r'(?m)^.*\b\w+Warning:.*$',o.text))
        # El ejercicio editable debe producir una salida visible en la propia celda,
        # no solo haber escrito stdout en el terminal del kernel.
        if path.parent.name.startswith('Facsímil ') and int(path.parent.name[-2:])>=13:
            practice=[c for c in nb.cells if c.cell_type=='code' and c.source.startswith('# @title ') and 'practica(r' in c.source]
            if not practice or any(not c.get('outputs') for c in practice):
                problems.append('falta resultado visible de la práctica editable')
            if figures<2:
                problems.append('faltan figuras conceptuales y medidas de esta ejecución')
        elif figures<1:
            problems.append('falta una figura visible de esta ejecución')
        total=sum(c.cell_type=='code' and not c.id.startswith('fixture-') for c in nb.cells)
        if executed!=total:problems.append(f'celdas ejecutadas {executed}/{total}')
    return {'path':path.relative_to(ROOT).as_posix(),'sha256':notebook_sha,
            'status':'failed' if problems else 'ok','seconds':round(time.monotonic()-t,2),
            'code_cells':total,'executed_cells':executed,'outputs':outputs,'figures':figures,
            'warnings':warnings,'errors':problems,'no_install_guard':not problems,'package_manager_attempts':attempts}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--facsimil',type=int,required=True,help='0 ejecuta el cuaderno cero y F01–F12; indica 13 o superior para autónomos')
    p.add_argument('--python',default=sys.executable)
    p.add_argument('--parallel',type=int,default=2)
    p.add_argument('--timeout',type=int,default=600,help='máximo por celda')
    p.add_argument('--solo',nargs='*',help='nombres de archivo exactos (diagnóstico local)')
    p.add_argument('--report',type=Path)
    p.add_argument('--figures-dir',type=Path,help='exportar las figuras reales de la ejecución a esta carpeta (QA visual)')
    p.add_argument('--repeat-practice',action='store_true',help='prueba separada de reejecución de las prácticas en el mismo kernel')
    args=p.parse_args()
    python=str(Path(args.python).absolute())
    if args.facsimil==0:
        paths=[ROOT/'00-antes-de-empezar.ipynb']+sorted(p for f in range(1,13) for p in (ROOT/f'Facsímil {f:02d}').glob('*.ipynb'))
    else:
        paths=sorted((ROOT/f'Facsímil {args.facsimil:02d}').glob('*.ipynb'))
    if args.solo:
        paths=[p for p in paths if p.name in args.solo]
        assert {p.name for p in paths}==set(args.solo),'faltan cuadernos pedidos'
    if not paths:raise SystemExit('No hay cuadernos')
    results=[]
    with ProcessPoolExecutor(max_workers=args.parallel) as pool:
        for fut in as_completed([pool.submit(run,(p,python,args.timeout,args.repeat_practice,args.figures_dir)) for p in paths]):
            r=fut.result();results.append(r)
            print(r['status'].upper(),r['path'],r['seconds'],f"{r['executed_cells']}/{r['code_cells']}",f"{r['figures']} figuras",flush=True)
            if r['errors']:print('\n'.join(r['errors']),flush=True)
            if r['warnings']:print('\n'.join(r['warnings']),flush=True)
    results.sort(key=lambda r:r['path'])
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True)
        args.report.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    print(f"{sum(r['status']=='ok' for r in results)}/{len(results)} Run All completos desde kernel limpio")
    if any(r['status']!='ok' for r in results):raise SystemExit(1)

if __name__=='__main__':main()
