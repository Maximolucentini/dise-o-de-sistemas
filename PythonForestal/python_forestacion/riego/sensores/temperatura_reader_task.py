from __future__ import annotations

import random
import threading
import time
from datetime import date
from typing import Optional

from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.constantes import SENSOR_TEMP_MAX, SENSOR_TEMP_MIN, INTERVALO_SENSOR_TEMPERATURA




class TemperaturaReaderTask(threading.Thread, Observable[float]):
    """
    US-010: Monitorear Temperatura en Tiempo Real

    - Se ejecuta en un thread separado (daemon=True).
    - Lee temperatura cada `intervalo_s` segundos (por defecto 2.0s).
    - Genera lecturas aleatorias en [-25, 50] °C.
    - Notifica a observadores (Observer) con `float` (Observable[float]).
    """

    def __init__(
        self,
        intervalo_s: float = INTERVALO_SENSOR_TEMPERATURA,
        tmin: float = SENSOR_TEMP_MIN,
        tmax: float = SENSOR_TEMP_MAX,
    ) -> None:
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)

        self._intervalo_s = float(intervalo_s)
        self._tmin = float(tmin)
        self._tmax = float(tmax)
        self._stop_event = threading.Event()
        self._ultima: Optional[float] = None

    # API pública -------------------------------------------------------------

    def run(self) -> None:
        """Bucle de lectura y notificación."""
        while not self._stop_event.is_set():
            temp = round(random.uniform(self._tmin, self._tmax), 1)  # p.ej. 22.5
            self._ultima = temp
            try:
                # Notificar a todos los observadores con el valor float
                self.notificar_observadores(temp)
            finally:
                # Dormir el intervalo configurado (permite detener entre lecturas)
                self._sleep_with_cancellation(self._intervalo_s)

    def detener(self) -> None:
        """Solicita la detención del thread (luego hacé join())."""
        self._stop_event.set()

    # Helpers opcionales ------------------------------------------------------

    def set_intervalo(self, segundos: float) -> None:
        """Actualiza el intervalo de lectura (segundos)."""
        self._intervalo_s = max(0.0, float(segundos))

    def get_intervalo(self) -> float:
        return self._intervalo_s

    def ultima_lectura(self) -> Optional[float]:
        """Devuelve la última temperatura emitida (o None si aún no hay)."""
        return self._ultima

    # Internos ----------------------------------------------------------------

    def _sleep_with_cancellation(self, seconds: float) -> None:
        """Dormir con posibilidad de cancelación rápida."""
        fin = time.time() + seconds
        while not self._stop_event.is_set() and time.time() < fin:
            time.sleep(0.05)
