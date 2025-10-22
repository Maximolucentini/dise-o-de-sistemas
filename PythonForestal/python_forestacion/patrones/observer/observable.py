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

