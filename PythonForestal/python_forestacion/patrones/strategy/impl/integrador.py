"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/patrones/strategy/impl
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/patrones/strategy/impl/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: absorcion_constante_strategy.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/patrones/strategy/impl/absorcion_constante_strategy.py
# ================================================================================

from __future__ import annotations
from datetime import date

from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy


class AbsorcionConstanteStrategy(AbsorcionAguaStrategy):
    """Hortalizas: absorción constante (en litros)."""

    def __init__(self, cantidad_constante: int) -> None:
        self._cantidad = int(cantidad_constante)

    def calcular_absorcion(
        self,
        fecha: date,
        temperatura: float,
        humedad: float,
        cultivo,
    ) -> int:
        return self._cantidad


# ================================================================================
# ARCHIVO 3/3: absorcion_seasonal_strategy.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/patrones/strategy/impl/absorcion_seasonal_strategy.py
# ================================================================================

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


