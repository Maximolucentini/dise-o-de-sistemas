from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from typing import ClassVar

@dataclass
class Tarea:
    """
    US-014 / US-016:
    - ID único (entero)
    - Fecha programada
    - Descripción
    - Completada (inicialmente False)  <-- US-016
    """
    id: int
    fecha: date
    descripcion: str
    completada: bool = False

    _ids_usados: ClassVar[set[int]] = set()  

    def __post_init__(self) -> None:
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("El ID de la tarea debe ser un entero positivo")
        if not isinstance(self.fecha, date):
            raise ValueError("La fecha programada debe ser datetime.date")
        if not isinstance(self.descripcion, str) or not self.descripcion.strip():
            raise ValueError("La descripción de la tarea no puede estar vacía")
        if self.id in Tarea._ids_usados:
            raise ValueError("El ID de la tarea debe ser único")
        Tarea._ids_usados.add(self.id)
        self.descripcion = self.descripcion.strip()

    # US-016: marcar como completada
    def completar(self) -> None:
        self.completada = True
