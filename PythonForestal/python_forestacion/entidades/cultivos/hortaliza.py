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
