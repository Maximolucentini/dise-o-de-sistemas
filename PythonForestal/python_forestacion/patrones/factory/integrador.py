"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/patrones/factory
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/patrones/factory/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: cultivo_factory.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/patrones/factory/cultivo_factory.py
# ================================================================================

from __future__ import annotations

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class CultivoFactory:
    """
    US-TECH-002: Factory Method para creación de cultivos.

    - Método estático: crear_cultivo(especie: str) -> Cultivo
    - Soporta: Pino, Olivo, Lechuga, Zanahoria
    - Usa diccionario de factories (sin if/elif cascades)
    - No usa lambdas: métodos dedicados _crear_*
    - Lanza ValueError si la especie es desconocida
    - Anotación de retorno: Cultivo (tipo base)
    """

    @staticmethod
    def crear_cultivo(especie: str) -> Cultivo:
        if not isinstance(especie, str) or not especie.strip():
            raise ValueError("La especie no puede estar vacía")

        clave = especie.strip().lower()
        factories = {
            "pino": CultivoFactory._crear_pino,
            "olivo": CultivoFactory._crear_olivo,
            "lechuga": CultivoFactory._crear_lechuga,
            "zanahoria": CultivoFactory._crear_zanahoria,
        }

        if clave not in factories:
            raise ValueError(f"Especie desconocida: {especie}")

        return factories[clave]()

    # ----------------- métodos dedicados -----------------

    @staticmethod
    def _crear_pino() -> Cultivo:
        from python_forestacion.entidades.cultivos.pino import Pino
        return Pino()

    @staticmethod
    def _crear_olivo() -> Cultivo:
        from python_forestacion.entidades.cultivos.olivo import Olivo
        return Olivo()

    @staticmethod
    def _crear_lechuga() -> Cultivo:
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        return Lechuga()

    @staticmethod
    def _crear_zanahoria() -> Cultivo:
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
        return Zanahoria()


