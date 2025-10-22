from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional, ClassVar
from datetime import date

from .tarea import Tarea
from .apto_medico import AptoMedico


@dataclass
class Trabajador:
    """
    US-014: Trabajador con tareas asignadas
    - DNI unico (entero)
    - Nombre completo
    - Lista de tareas (puede ser vacia)
    - Apto medico (inicialmente None / no apto)
    """
    dni: int
    nombre: str
    tareas: List[Tarea] = field(default_factory=list)
    apto_medico: Optional[AptoMedico] = None

    # Registro COMPARTIDO por la clase para asegurar unicidad de DNI
    _dnis_usados: ClassVar[set[int]] = set()

    def __post_init__(self) -> None:
        if not isinstance(self.dni, int) or self.dni <= 0:
            raise ValueError("El DNI debe ser un entero positivo")

        if not isinstance(self.nombre, str) or not self.nombre.strip():
            raise ValueError("El nombre no puede estar vacio")

        if self.dni in Trabajador._dnis_usados:
            raise ValueError("El DNI debe ser unico")
        Trabajador._dnis_usados.add(self.dni)

        # normalizar
        self.nombre = self.nombre.strip()

    # helpers
    def asignar_tarea(self, tarea: Tarea) -> None:
        """Agrega una tarea a la lista del trabajador."""
        if not isinstance(tarea, Tarea):
            raise ValueError("Debe asignar una instancia de Tarea")
        self.tareas.append(tarea)

    def set_apto_medico(self, apto: bool | AptoMedico) -> None:
        """
        Mantiene la firma original pero acepta:
        - bool: crea un AptoMedico basico con la fecha de hoy
        - AptoMedico: lo asigna directamente
        """
        if isinstance(apto, AptoMedico):
            self.apto_medico = apto
        else:
            self.apto_medico = AptoMedico(
                apto=bool(apto),
                fecha_emision=date.today(),
                observaciones="",
            )

    
    def get_apto_medico(self) -> AptoMedico:
        """
        Devuelve el apto actual si existe; si no, retorna un AptoMedico 'no apto'.
        Permite usar trabajador.get_apto_medico().esta_apto().
        """
        if self.apto_medico is not None:
            return self.apto_medico
        return AptoMedico(
            apto=False,
            fecha_emision=date.today(),
            observaciones="Sin apto vigente",
        )
