from __future__ import annotations
from typing import Generic, List, Optional, Type, TypeVar

T = TypeVar("T")


class Paquete(Generic[T]):
    """
    Paquete genérico tipo-seguro para productos cosechados.
    - id_paquete: identificador autoincremental
    - tipo: clase del contenido (p.ej., Lechuga, Pino)
    - items: lista de elementos del tipo T
    """
    _NEXT_ID: int = 1

    def __init__(self, tipo: Type[T], items: Optional[List[T]] = None) -> None:
        self.id_paquete: int = Paquete._NEXT_ID
        Paquete._NEXT_ID += 1

        self.tipo: Type[T] = tipo
        self.items: List[T] = list(items) if items else []

    # API
    def agregar(self, item: T) -> None:
        if not isinstance(item, self.tipo):
            raise TypeError(f"Elemento no es del tipo de paquete: {self.tipo}")
        self.items.append(item)

    def cantidad(self) -> int:
        return len(self.items)

    def mostrar_contenido_caja(self) -> None:
        nombre_tipo = getattr(self.tipo, "__name__", str(self.tipo))
        print("Contenido de la caja:")
        print(f"Tipo: {nombre_tipo}")
        print(f"Cantidad: {self.cantidad()}")
        print(f"ID Paquete: {self.id_paquete}")
        print()
