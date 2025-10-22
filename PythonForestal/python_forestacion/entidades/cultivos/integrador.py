"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 9
"""

# ================================================================================
# ARCHIVO 1/9: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/9: arbol.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/arbol.py
# ================================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.cultivo import Cultivo

@dataclass
class Arbol(Cultivo):
    """Base para árboles (Pino, Olivo)."""
    altura_m: float = 0.0

    def set_altura(self, altura: float) -> None:
        altura = float(altura)
        if altura < 0:
            raise ValueError("La altura no puede ser negativa")
        self.altura_m = altura

    def crecer(self, delta: float) -> None:
        """Suma a la altura actual (se usa en el riego de US-008)."""
        self.set_altura(self.altura_m + float(delta))


# ================================================================================
# ARCHIVO 3/9: cultivo.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/cultivo.py
# ================================================================================

from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Cultivo:
    """Base simple para cualquier cultivo."""
    nombre: str = "Cultivo"

    def set_nombre(self, nombre: str) -> None:
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self.nombre = nombre.strip()








# ================================================================================
# ARCHIVO 4/9: hortaliza.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/hortaliza.py
# ================================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.cultivo import Cultivo

@dataclass
class Hortaliza(Cultivo):
    """Base para hortalizas (Lechuga, Zanahoria)."""
    invernadero: bool = False
    agua_l: float = 0.0

    def set_invernadero(self, valor: bool) -> None:
        self.invernadero = bool(valor)

    def agregar_agua(self, litros: float) -> None:
        litros = float(litros)
        if litros < 0:
            raise ValueError("El agua no puede ser negativa")
        self.agua_l += litros

    def set_agua(self, litros: float) -> None:
        litros = float(litros)
        if litros < 0:
            raise ValueError("El agua no puede ser negativa")
        self.agua_l = litros


# ================================================================================
# ARCHIVO 5/9: lechuga.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/lechuga.py
# ================================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza

@dataclass
class Lechuga(Hortaliza):
    """
    US-006: siempre en invernadero; el service fija agua inicial 1L.
    """
    nombre: str = "Lechuga"
    variedad: str = "Crespa"
    invernadero: bool = True  # override del default de Hortaliza

    def set_variedad(self, variedad: str) -> None:
        if not isinstance(variedad, str) or not variedad.strip():
            raise ValueError("La variedad no puede estar vacía")
        self.variedad = variedad.strip()


# ================================================================================
# ARCHIVO 6/9: olivo.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/olivo.py
# ================================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna

@dataclass
class Olivo(Arbol):
    nombre: str = "Olivo"
    # altura_m hereda de Arbol (default 0.0)
    tipo_aceituna: TipoAceituna = TipoAceituna.ARBEQUINA

    def set_tipo_aceituna(self, tipo: TipoAceituna) -> None:
        if not isinstance(tipo, TipoAceituna):
            raise ValueError("Tipo de aceituna inválido")
        self.tipo_aceituna = tipo



# ================================================================================
# ARCHIVO 7/9: pino.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/pino.py
# ================================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.arbol import Arbol

@dataclass
class Pino(Arbol):
    nombre: str = "Pino"
    # altura_m hereda de Arbol (default 0.0)


# ================================================================================
# ARCHIVO 8/9: tipo_aceituna.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/tipo_aceituna.py
# ================================================================================

from __future__ import annotations
from enum import Enum


class TipoAceituna(Enum):
    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"

    def __str__(self) -> str:
        return self.value


# ================================================================================
# ARCHIVO 9/9: zanahoria.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/zanahoria.py
# ================================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza

@dataclass
class Zanahoria(Hortaliza):
    """
    US-007: no requiere invernadero; agua inicial 0L (lo fija el service).
    """
    nombre: str = "Zanahoria"
    es_baby: bool = False  # True => baby carrot

    
    def is_baby_carrot(self) -> bool:
        return bool(self.es_baby)

    def set_baby(self, baby: bool) -> None:
        self.es_baby = bool(baby)


