from __future__ import annotations

from datetime import date
from typing import Optional

from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy


class CultivoService:
    """Servicio base que delega el cálculo de absorción a la Strategy inyectada."""

    def __init__(self, estrategia_absorcion: AbsorcionAguaStrategy) -> None:
        self._estrategia_absorcion = estrategia_absorcion

    # Delegación (como en la consigna)
    def absorber_agua(
        self,
        cultivo,
        fecha: date,
        temperatura: float,
        humedad: float,
    ) -> int:
        litros = int(
            self._estrategia_absorcion.calcular_absorcion(
                fecha, temperatura, humedad, cultivo
            )
        )
        # Actualizar agua del cultivo (tolera distintos modelos: método o atributo)
        actual = None
        if hasattr(cultivo, "get_agua"):
            actual = cultivo.get_agua()
        elif hasattr(cultivo, "agua_l"):
            actual = getattr(cultivo, "agua_l")
        else:
            actual = 0

        nuevo = int(actual) + litros

        if hasattr(cultivo, "set_agua"):
            cultivo.set_agua(nuevo)
        elif hasattr(cultivo, "agua_l"):
            setattr(cultivo, "agua_l", nuevo)
        # si no existe almacenamiento de agua, igual devolvemos litros absorbidos
        return litros
