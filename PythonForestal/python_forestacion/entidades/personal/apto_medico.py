from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class AptoMedico:
    """
    US-015: Apto médico de un trabajador
    - apto: True/False
    - fecha_emision: date
    - observaciones: opcional
    """
    apto: bool
    fecha_emision: date
    observaciones: Optional[str] = None

    def esta_apto(self) -> bool:
        """Devuelve True si el trabajador está apto para trabajar."""
        return bool(self.apto)
