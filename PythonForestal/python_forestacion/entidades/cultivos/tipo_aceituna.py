from __future__ import annotations
from enum import Enum


class TipoAceituna(Enum):
    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"

    def __str__(self) -> str:
        return self.value
