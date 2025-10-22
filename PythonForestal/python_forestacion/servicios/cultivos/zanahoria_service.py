from __future__ import annotations
from typing import List, Type

from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.excepciones import SuperficieInsuficienteException
from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy,
)
from python_forestacion.constantes import (
    SUPERFICIE_PINO, SUPERFICIE_OLIVO, SUPERFICIE_LECHUGA, SUPERFICIE_ZANAHORIA,
    AGUA_INICIAL_ZANAHORIA, ABSORCION_CONSTANTE_HORTALIZA,
)


class ZanahoriaService(CultivoService):
    """US-007: Plantar Zanahorias (baby o regular) + Strategy (constante)."""

    def __init__(self) -> None:
        super().__init__(AbsorcionConstanteStrategy(ABSORCION_CONSTANTE_HORTALIZA))

    @staticmethod
    def _superficie_ocupada(plantacion) -> float:
        superficies: dict[Type, float] = {
            Pino: SUPERFICIE_PINO,
            Olivo: SUPERFICIE_OLIVO,
            Lechuga: SUPERFICIE_LECHUGA,
            Zanahoria: SUPERFICIE_ZANAHORIA,
        }
        return sum(superficies.get(type(c), 0.0) for c in plantacion.cultivos)

    def plantar(self, plantacion, cantidad: int, baby: bool = False) -> List[Zanahoria]:
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError("La cantidad de zanahorias debe ser un entero positivo")

        ocupada = self._superficie_ocupada(plantacion)
        disponible = plantacion.superficie_m2 - ocupada
        requerida = float(cantidad) * SUPERFICIE_ZANAHORIA
        if requerida > disponible:
            raise SuperficieInsuficienteException(
                superficie_plantacion=ocupada + requerida,
                superficie_tierra=plantacion.superficie_m2,
            )

        sembradas: List[Zanahoria] = []
        for _ in range(cantidad):
            z: Zanahoria = CultivoFactory.crear_cultivo("Zanahoria")
            z.invernadero = False
            z.agua_l = AGUA_INICIAL_ZANAHORIA
            z.es_baby = bool(baby)
            sembradas.append(z)
            plantacion.cultivos.append(z)

        return sembradas

