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






