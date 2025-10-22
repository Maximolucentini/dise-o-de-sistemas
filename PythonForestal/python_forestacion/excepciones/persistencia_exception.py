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
