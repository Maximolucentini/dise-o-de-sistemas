"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/patrones/singleton
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/patrones/singleton/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: singleton.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/patrones/singleton/singleton.py
# ================================================================================

from __future__ import annotations
from threading import Lock

class Singleton:
    """
    Patrón Singleton thread-safe con:
    - lazy initialization
    - double-checked locking
    - __new__ para controlar la instanciación
    - get_instance() como acceso recomendado

    Modo de uso:
        class MiClase(Singleton):
            def _init_singleton(self):  # (opcional) init perezoso de la instancia
                ...

    Cada subclase tiene su propia _instance y _lock.
    """
    _instance = None
    _lock: Lock = Lock()

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:               # 1) check
            with cls._lock:                     #    thread-safe
                if cls._instance is None:       # 2) double-check
                    cls._instance = super().__new__(cls)
                    # hook de inicialización perezosa por subclase
                    init_hook = getattr(cls._instance, "_init_singleton", None)
                    if callable(init_hook):
                        init_hook()
        return cls._instance

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls()  # dispare __new__
        return cls._instance


