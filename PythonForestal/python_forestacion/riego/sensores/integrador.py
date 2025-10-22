"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/riego/sensores
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/riego/sensores/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: humedad_reader_task.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/riego/sensores/humedad_reader_task.py
# ================================================================================

from __future__ import annotations

import random
import threading
import time
from typing import Optional

# Observable genérico (ajustá el import si tu ruta difiere)
from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.constantes import SENSOR_HUMEDAD_MAX, SENSOR_HUMEDAD_MIN, INTERVALO_SENSOR_HUMEDAD


class HumedadReaderTask(threading.Thread, Observable[float]):
    """
    US-011: Monitorear Humedad en Tiempo Real

    - Se ejecuta en un thread separado (daemon=True).
    - Lee humedad cada `intervalo_s` segundos (por defecto 3.0s).
    - Genera lecturas aleatorias en [0, 100] %.
    - Notifica a observadores (Observer) con `float` (Observable[float]).
    - Soporta detención graciosa con join(timeout=...).
    """

    def __init__(
        self,
        intervalo_s: float = INTERVALO_SENSOR_HUMEDAD,
        hmin: float = SENSOR_HUMEDAD_MIN,
        hmax: float = SENSOR_HUMEDAD_MAX,
    ) -> None:
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)

        self._intervalo_s = float(intervalo_s)
        self._hmin = float(hmin)
        self._hmax = float(hmax)
        self._stop_event = threading.Event()
        self._ultima: Optional[float] = None

    # ------------------------------------------------------------------ API --
    def run(self) -> None:
        """Bucle de lectura y notificación."""
        while not self._stop_event.is_set():
            humedad = round(random.uniform(self._hmin, self._hmax), 1)  
            self._ultima = humedad
            try:
                # Notificar a todos los observadores con el valor float
                self.notificar_observadores(humedad)
            finally:
                # Dormir el intervalo configurado (permite detener entre lecturas)
                self._sleep_with_cancellation(self._intervalo_s)

    def detener(self) -> None:
        """Solicita la detención del thread (luego hacé join())."""
        self._stop_event.set()

    # ------------------------------------------------------------- Helpers ---
    def set_intervalo(self, segundos: float) -> None:
        """Actualiza el intervalo de lectura (segundos)."""
        self._intervalo_s = max(0.0, float(segundos))

    def get_intervalo(self) -> float:
        return self._intervalo_s

    def ultima_lectura(self) -> Optional[float]:
        """Devuelve la última humedad emitida (o None si aún no hay)."""
        return self._ultima

    # --------------------------------------------------------------- Interno -
    def _sleep_with_cancellation(self, seconds: float) -> None:
        """Dormir con posibilidad de cancelación rápida."""
        fin = time.time() + seconds
        while not self._stop_event.is_set() and time.time() < fin:
            time.sleep(0.05)


# ================================================================================
# ARCHIVO 3/3: temperatura_reader_task.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/riego/sensores/temperatura_reader_task.py
# ================================================================================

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


