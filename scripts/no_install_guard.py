"""Guardia de pruebas: ninguna ejecución de cuaderno modifica el runtime.

La snapshot de distribuciones detecta cambios de paquetes. El audit hook y
los binarios trampa rechazan los gestores de paquetes/venv antes de su uso.
No se presentan como una barrera de seguridad para código arbitrario.
"""
import re
from pathlib import Path
MANAGERS=('pip','pip3','pip3.12','pip3.13','apt','apt-get','dpkg','conda','mamba','micromamba','uv','poetry','easy_install','brew')

def prohibited(command):
    if isinstance(command,(list,tuple)):command=' '.join(map(str,command))
    command=str(command)
    manager=r'(?:^|[\s/])(?:pip(?:\d+(?:\.\d+)?)?|apt(?:-get)?|dpkg|conda|mamba|micromamba|uv|poetry|easy_install|brew)(?:\s|$)'
    return bool(re.search(manager,command,re.I) or re.search(r'(?:^|\s)-m\s+(?:venv|ensurepip)(?:\s|$)',command))

WATCH=r'''import importlib.metadata as _guard_metadata
import sys as _guard_sys, venv as _guard_venv, re as _guard_re, os as _guard_os
_guard_host_before={d.metadata['Name']:d.version for d in _guard_metadata.distributions()}
def _guard_note(command):
    if _guard_os.environ.get('COLAB_GUARD_LOG'):
        with open(_guard_os.environ['COLAB_GUARD_LOG'],'a',encoding='utf-8') as _guard_file:_guard_file.write(str(command)+'\n')
def _guard_command(command):
    if isinstance(command,(list,tuple)):command=' '.join(map(str,command))
    command=str(command)
    manager=r'(?:^|[\s/])(?:pip(?:\d+(?:\.\d+)?)?|apt(?:-get)?|dpkg|conda|mamba|micromamba|uv|poetry|easy_install|brew)(?:\s|$)'
    if _guard_re.search(manager,command,_guard_re.I) or _guard_re.search(r'(?:^|\s)-m\s+(?:venv|ensurepip)(?:\s|$)',command):
        _guard_note(command)
        raise AssertionError('Run All no puede gestionar paquetes o crear entornos: '+command)
def _guard_audit(event,args):
    if event=='subprocess.Popen': _guard_command(args[1])
    if event in ('os.system','os.exec','os.posix_spawn'): _guard_command(args[0] if event=='os.system' else args[1])
    if event=='import' and str(args[0]).startswith(('pip._internal','ensurepip')):
        _guard_note('import '+str(args[0]))
        raise AssertionError('Run All no puede importar un instalador')
def _guard_venv_create(*args,**kwargs):
    _guard_note('venv.EnvBuilder.create')
    raise AssertionError('Run All no crea venv')
_guard_sys.addaudithook(_guard_audit)
_guard_venv.EnvBuilder.create=_guard_venv_create
'''
AFTER="""assert {d.metadata['Name']:d.version for d in _guard_metadata.distributions()}==_guard_host_before, 'El cuaderno modificó las versiones del runtime'
print('Guardia: paquetes del runtime intactos; sin gestores de paquetes o venv.')"""

def prepare(path):
    path.mkdir();bin=path/'bin';bin.mkdir()
    for name in MANAGERS:
        target=bin/name;target.write_text('#!/bin/sh\nprintf "%s\\n" "$0 $*" >> "$COLAB_GUARD_LOG"\necho "Instalador prohibido durante Run All" >&2\nexit 99\n');target.chmod(0o755)
    # También los subprocess Python que heredan PYTHONPATH ejecutan la guardia.
    # Los Makefiles canónicos que fijan PYTHONPATH=ops mantienen pruebas
    # originales; el PATH trampa y snapshot del host siguen activos.
    (path/'sitecustomize.py').write_text(WATCH)
    return bin
