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
