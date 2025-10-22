"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/excepciones
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 6
"""

# ================================================================================
# ARCHIVO 1/6: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/__init__.py
# ================================================================================

from .forestacion_exception import ForestacionException
from .agua_agotada_exception import AguaAgotadaException
from .superficie_insuficiente_exception import SuperficieInsuficienteException
from .persistencia_exception import PersistenciaException
from .mensajes_exception import MensajesException

__all__ = [
    "ForestacionException",
    "AguaAgotadaException",
    "SuperficieInsuficienteException",
    "PersistenciaException",
    "MensajesException",
]


# ================================================================================
# ARCHIVO 2/6: agua_agotada_exception.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/agua_agotada_exception.py
# ================================================================================

from .forestacion_exception import ForestacionException

class AguaAgotadaException(ForestacionException):
    def __init__(self, requerido: float, disponible: float):
        super().__init__(
            f"Agua insuficiente: requiere {requerido:.2f} L y hay {disponible:.2f} L."
        )
        self.requerido = float(requerido)
        self.disponible = float(disponible)


# ================================================================================
# ARCHIVO 3/6: forestacion_exception.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/forestacion_exception.py
# ================================================================================

class ForestacionException(Exception):
    """Excepción base del dominio de Forestación."""
    pass


# ================================================================================
# ARCHIVO 4/6: mensajes_exception.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/mensajes_exception.py
# ================================================================================

from .forestacion_exception import ForestacionException

class MensajesException(ForestacionException):
    """Errores de mensajería/notificación/sensores."""
    pass


# ================================================================================
# ARCHIVO 5/6: persistencia_exception.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/persistencia_exception.py
# ================================================================================

from __future__ import annotations
from enum import Enum

class TipoOperacionPersistencia(Enum):
    LECTURA = "lectura"
    ESCRITURA = "escritura"

class PersistenciaException(Exception):
    def __init__(self, user_message: str, nombre_archivo: str | None, 
                 tipo_operacion: TipoOperacionPersistencia, causa: Exception | None = None) -> None:
        super().__init__(user_message)
        self._user_message = user_message
        self._nombre_archivo = nombre_archivo
        self._tipo_operacion = tipo_operacion
        self.__cause__ = causa  

    
    def get_user_message(self) -> str:
        return self._user_message

    def get_nombre_archivo(self) -> str | None:
        return self._nombre_archivo

    def get_tipo_operacion(self) -> TipoOperacionPersistencia:
        return self._tipo_operacion


# ================================================================================
# ARCHIVO 6/6: superficie_insuficiente_exception.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/superficie_insuficiente_exception.py
# ================================================================================

from .forestacion_exception import ForestacionException

class SuperficieInsuficienteException(ForestacionException):
    def __init__(self, superficie_plantacion: float, superficie_tierra: float):
        msg = (f"La superficie de la plantación ({superficie_plantacion} m²) "
               f"excede la superficie de la tierra ({superficie_tierra} m²).")
        super().__init__(msg)
        self.superficie_plantacion = float(superficie_plantacion)
        self.superficie_tierra = float(superficie_tierra)


