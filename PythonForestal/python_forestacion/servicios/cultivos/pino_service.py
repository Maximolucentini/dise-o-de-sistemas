from __future__ import annotations
from typing import List, Type

from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.excepciones import SuperficieInsuficienteException
from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy,
)
from python_forestacion.constantes import (
    SUPERFICIE_PINO, SUPERFICIE_OLIVO, SUPERFICIE_LECHUGA, SUPERFICIE_ZANAHORIA,
    AGUA_INICIAL_PINO, ALTURA_INICIAL_ARBOL,
)


class PinoService(CultivoService):
    """US-004: Plantar Pinos en Plantación + Strategy de absorción (estacional)."""

    def __init__(self) -> None:
        super().__init__(AbsorcionSeasonalStrategy())

    @staticmethod
    def _superficie_ocupada(plantacion) -> float:
        superficies: dict[Type, float] = {
            Pino: SUPERFICIE_PINO,
            Olivo: SUPERFICIE_OLIVO,
            Lechuga: SUPERFICIE_LECHUGA,
            Zanahoria: SUPERFICIE_ZANAHORIA,
        }
        return sum(superficies.get(type(c), 0.0) for c in plantacion.cultivos)

    def plantar(self, plantacion, cantidad: int) -> List[Pino]:
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError("La cantidad de pinos debe ser un entero positivo")

        ocupada = self._superficie_ocupada(plantacion)
        disponible = plantacion.superficie_m2 - ocupada
        requerida = float(cantidad) * SUPERFICIE_PINO
        if requerida > disponible:
            raise SuperficieInsuficienteException(
                superficie_plantacion=ocupada + requerida,
                superficie_tierra=plantacion.superficie_m2,
            )

        sembrados: List[Pino] = []
        for _ in range(cantidad):
            p: Pino = CultivoFactory.crear_cultivo("Pino")  # Factory Method
            p.altura_m = ALTURA_INICIAL_ARBOL
            p.agua_l = AGUA_INICIAL_PINO
            sembrados.append(p)
            plantacion.cultivos.append(p)

        return sembrados

