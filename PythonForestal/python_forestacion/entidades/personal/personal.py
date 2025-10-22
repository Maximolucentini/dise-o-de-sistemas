from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Tarea:
    nombre: str
    descripcion: str

@dataclass
class AptoMedico:
    apto: bool
    observaciones: str = ''

@dataclass
class Trabajador:
    nombre: str
    tareas: List[Tarea] = field(default_factory=list)
    apto_medico: Optional[AptoMedico] = None

    def asignar_tarea(self, tarea: Tarea) -> None:
        self.tareas.append(tarea)

    def asignar_apto(self, apto: AptoMedico) -> None:
        self.apto_medico = apto

    def ejecutar_tareas(self) -> List[str]:
        ejecuciones = [f"{self.nombre} ejecuta: {t.nombre}" for t in self.tareas]
        return ejecuciones
