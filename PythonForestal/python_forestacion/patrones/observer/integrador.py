"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/patrones/observer
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/patrones/observer/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: observable.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/patrones/observer/observable.py
# ================================================================================

from __future__ import annotations
from abc import ABC
from threading import Lock
from typing import Generic, List, TypeVar

from python_forestacion.patrones.observer.observer import Observer

T = TypeVar("T")


class Observable(Generic[T], ABC):
    """
    Observable genérico (tipo-seguro).
    - Soporta múltiples observadores.
    - Notificaciones thread-safe (copia bajo lock).
    """

    def __init__(self) -> None:
        self._observadores: List[Observer[T]] = []
        self._lock = Lock()

    # --- API requerida ---

    def agregar_observador(self, observador: Observer[T]) -> None:
        """Registra un observador (si no estaba registrado)."""
        with self._lock:
            if observador not in self._observadores:
                self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """Elimina un observador si estaba registrado."""
        with self._lock:
            if observador in self._observadores:
                self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """
        Notifica a todos los observadores con el evento.
        Se hace una copia bajo lock para evitar condiciones de carrera.
        """
        with self._lock:
            snapshot = list(self._observadores)
        for obs in snapshot:
            try:
                obs.actualizar(evento)
            except Exception:
                
                pass



# ================================================================================
# ARCHIVO 3/3: observer.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/patrones/observer/observer.py
# ================================================================================

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")


class Observer(Generic[T], ABC):
    """Interfaz genérica de observador (tipo-seguro)."""

    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """Recibe el evento (de tipo T)."""
        raise NotImplementedError


