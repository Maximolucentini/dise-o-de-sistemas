from __future__ import annotations
from typing import List, Type

from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
from python_forestacion.excepciones import SuperficieInsuficienteException
from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy,
)
from python_forestacion.constantes import (
    SUPERFICIE_PINO, SUPERFICIE_OLIVO, SUPERFICIE_LECHUGA, SUPERFICIE_ZANAHORIA,
    AGUA_INICIAL_OLIVO, ALTURA_INICIAL_OLIVO,
)


class OlivoService(CultivoService):
    """US-005: Plantar Olivos + tipo de aceituna + Strategy (estacional)."""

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

    def plantar(
        self,
        plantacion,
        cantidad: int,
        tipo_aceituna: TipoAceituna | None = None,
    ) -> List[Olivo]:
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError("La cantidad de olivos debe ser un entero positivo")

        ocupada = self._superficie_ocupada(plantacion)
        disponible = plantacion.superficie_m2 - ocupada
        requerida = float(cantidad) * SUPERFICIE_OLIVO
        if requerida > disponible:
            raise SuperficieInsuficienteException(
                superficie_plantacion=ocupada + requerida,
                superficie_tierra=plantacion.superficie_m2,
            )

        if tipo_aceituna is None:
            tipo_aceituna = TipoAceituna.ARBEQUINA

        sembrados: List[Olivo] = []
        for _ in range(cantidad):
            o: Olivo = CultivoFactory.crear_cultivo("Olivo")
            o.altura_m = ALTURA_INICIAL_OLIVO
            o.agua_l = AGUA_INICIAL_OLIVO
            o.tipo_aceituna = tipo_aceituna
            sembrados.append(o)
            plantacion.cultivos.append(o)

        return sembrados

