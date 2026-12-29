#!/usr/bin/env python3
"""Comprueba que un subprocess hereda el bloqueo real de red del runner."""
import subprocess,sys
CHILD='''import socket,errno
try:
    socket.create_connection(('192.0.2.1',443),timeout=.2)
except OSError as e:
    assert e.errno in {errno.ENETUNREACH,errno.EHOSTUNREACH,errno.EPERM,errno.EACCES},repr(e)
    print('Conexión de prueba bloqueada en subprocess:',e.errno)
else:raise AssertionError('Subprocess tiene red externa')
'''
subprocess.run([sys.executable,'-c',CHILD],check=True)
