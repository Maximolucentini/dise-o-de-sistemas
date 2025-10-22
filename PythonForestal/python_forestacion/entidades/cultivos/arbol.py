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
