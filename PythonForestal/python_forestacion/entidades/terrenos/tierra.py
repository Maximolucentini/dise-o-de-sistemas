from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


@dataclass
class Tierra:
    padron_catastral: int
    superficie_m2: float
    domicilio: str

    
    _finca: Optional["Plantacion"] = field(default=None, init=False, repr=False)

    def set_superficie(self, nueva: float) -> None:
        if nueva <= 0:
            raise ValueError("La superficie debe ser mayor a 0")
        self.superficie_m2 = float(nueva)

    # === API de finca  ===
    def set_finca(self, finca: "Plantacion") -> None:
        self._finca = finca

    def get_finca(self) -> "Plantacion":
        if self._finca is None:
            raise ValueError("La tierra no tiene una finca asociada")
        return self._finca
