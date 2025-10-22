from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Herramienta:
    """
    US-016: Herramienta utilizada por el trabajador al ejecutar tareas.
    - id_herramienta: entero identificatorio.
    - nombre: opcional; por defecto "Pala" para coincidir con el ejemplo.
    """
    id_herramienta: int
    nombre: str = "Pala"

    def set_nombre(self, nombre: str) -> None:
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre de la herramienta no puede estar vacío")
        self.nombre = nombre.strip()
