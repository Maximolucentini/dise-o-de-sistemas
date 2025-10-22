"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 6
"""

# ================================================================================
# ARCHIVO 1/6: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/6: apto_medico.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/apto_medico.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/6: herramienta.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/herramienta.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 4/6: personal.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/personal.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 5/6: tarea.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/tarea.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 6/6: trabajador.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/trabajador.py
# ================================================================================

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


