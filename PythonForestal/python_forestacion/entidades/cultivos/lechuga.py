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
