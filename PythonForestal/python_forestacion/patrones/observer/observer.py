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
