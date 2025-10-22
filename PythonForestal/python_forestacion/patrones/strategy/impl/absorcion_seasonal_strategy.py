from __future__ import annotations
from datetime import date

from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy
from python_forestacion.constantes import (
    MES_INICIO_VERANO,
    MES_FIN_VERANO,
    ABSORCION_SEASONAL_VERANO,
    ABSORCION_SEASONAL_INVIERNO,
)


class AbsorcionSeasonalStrategy(AbsorcionAguaStrategy):
    """
    Árboles: absorción estacional.
    - Verano (mes ∈ [MES_INICIO_VERANO, MES_FIN_VERANO]) -> ABSORCION_SEASONAL_VERANO
    - Invierno (resto del año) -> ABSORCION_SEASONAL_INVIERNO
    """

    def calcular_absorcion(
        self,
        fecha: date,
        temperatura: float,
        humedad: float,
        cultivo,
    ) -> int:
        mes = int(fecha.month)
        if MES_INICIO_VERANO <= mes <= MES_FIN_VERANO:
            return int(ABSORCION_SEASONAL_VERANO)
        return int(ABSORCION_SEASONAL_INVIERNO)
