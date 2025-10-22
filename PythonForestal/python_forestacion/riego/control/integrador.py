"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/riego/control
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/riego/control/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: control_riego_task.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/riego/control/control_riego_task.py
# ================================================================================

from __future__ import annotations

import threading
import time
from typing import Optional, Protocol

# Patron Observer 
from python_forestacion.patrones.observer.observer import Observer  # Observer[float]
from python_forestacion.patrones.observer.observable import Observable  # Observable[float]
from python_forestacion.excepciones import AguaAgotadaException
from python_forestacion.constantes import  INTERVALO_CONTROL_RIEGO, TEMP_MAX_RIEGO, TEMP_MIN_RIEGO, HUMEDAD_MAX_RIEGO




class ControlRiegoTask(threading.Thread):
    """
    US-012: Control automático de riego basado en sensores

    - Hilo daemon separado.
    - Evalúa cada 2.5 s (configurable por constante).
    - Observa sensores de temperatura y humedad (Observable[float]).
    - Riega cuando: 8°C <= T <= 15°C  y  H < 50%.
    - No riega si no se cumplen condiciones.
    - Maneja excepción si no hay agua disponible.
    - Sensores recibidos por inyección de dependencias.
    """

    def __init__(
        self,
        sensor_temperatura: Observable[float],
        sensor_humedad: Observable[float],
        plantacion,
        plantacion_service,
    ) -> None:
        super().__init__(daemon=True)

        self._sensor_temp = sensor_temperatura
        self._sensor_hum = sensor_humedad
        self._plantacion = plantacion
        self._plantacion_service = plantacion_service

        self._stop_event = threading.Event()
        self._last_temp: Optional[float] = None
        self._last_hum: Optional[float] = None

        # Observadores dedicados (Observer[float]) para distinguir origen
        self._obs_temp = _ObserverTemperatura(self)
        self._obs_hum = _ObserverHumedad(self)

        # Suscripción a sensores (Observable[float])
        self._sensor_temp.agregar_observador(self._obs_temp)
        self._sensor_hum.agregar_observador(self._obs_hum)

    # ---------------- API de thread ----------------

    def run(self) -> None:
        while not self._stop_event.is_set():
            self._evaluar_y_regar_si_corresponde()
            self._sleep_with_cancellation(INTERVALO_CONTROL_RIEGO)

    def detener(self) -> None:
        self._stop_event.set()

    # -------------- Lógica de decisión -------------

    def _evaluar_y_regar_si_corresponde(self) -> None:
        temp = self._last_temp
        hum = self._last_hum
        # Si aún no hay lecturas de ambos sensores, no hacemos nada
        if temp is None or hum is None:
            return

        if (TEMP_MIN_RIEGO <= temp <= TEMP_MAX_RIEGO) and (hum < HUMEDAD_MAX_RIEGO):
            try:
                self._plantacion_service.regar(self._plantacion)
            except AguaAgotadaException:
                # No explota el hilo: simplemente no riega por falta de agua
                pass
        else:
            # Condiciones no cumplidas → no regar
            pass

    # -------------------- Helpers ------------------

    def _sleep_with_cancellation(self, seconds: float) -> None:
        end = time.time() + float(seconds)
        while not self._stop_event.is_set() and time.time() < end:
            time.sleep(0.05)

    # Setters internos usados por los observadores dedicados
    def _set_temp(self, valor: float) -> None:
        self._last_temp = float(valor)

    def _set_hum(self, valor: float) -> None:
        self._last_hum = float(valor)


# ==================================================
# Observadores dedicados (Observer[float])
# ==================================================

class _ObserverTemperatura(Observer[float]):
    """Actualiza la última lectura de temperatura en ControlRiegoTask."""
    def __init__(self, control: ControlRiegoTask) -> None:
        self._control = control

    def actualizar(self, valor: float) -> None:
        self._control._set_temp(valor)


class _ObserverHumedad(Observer[float]):
    """Actualiza la última lectura de humedad en ControlRiegoTask."""
    def __init__(self, control: ControlRiegoTask) -> None:
        self._control = control

    def actualizar(self, valor: float) -> None:
        self._control._set_hum(valor)


