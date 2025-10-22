from __future__ import annotations
from typing import Callable, Dict, Any
from datetime import date

from python_forestacion.patrones.singleton.singleton import Singleton

# Tipos de cultivos
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

# Servicios por tipo (inyectan Strategy de absorción)
from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService

# Constantes 
from python_forestacion.constantes import (
    SUPERFICIE_PINO,
    SUPERFICIE_OLIVO,
    SUPERFICIE_LECHUGA,
    SUPERFICIE_ZANAHORIA,
)


class CultivoServiceRegistry(Singleton):
    """
    Registry para **dispatch polimórfico** (US-TECH-005) + Singleton.

    - Diccionarios de handlers por tipo (O(1) lookup)
    - absorber_agua(...) usa dispatch automático al servicio correcto
    - mostrar_datos(...) usa dispatch automático a un presentador dedicado
    - Sin lambdas: métodos de instancia dedicados
    - Lanza ValueError si un tipo no está registrado
    """

    # Hook llamado por el Singleton al crear la única instancia
    def _init_singleton(self) -> None:
        # Instancias de servicios (inyectan Strategy según tipo)
        self._pino_service = PinoService()
        self._olivo_service = OlivoService()
        self._lechuga_service = LechugaService()
        self._zanahoria_service = ZanahoriaService()

        # ----- Diccionarios de handlers (sin lambdas) -----
        # Absorción de agua: despacha al servicio correcto
        self._absorber_agua_handlers: Dict[type, Callable[..., int]] = {
            Pino: self._absorber_agua_pino,
            Olivo: self._absorber_agua_olivo,
            Lechuga: self._absorber_agua_lechuga,
            Zanahoria: self._absorber_agua_zanahoria,
        }

        # Presentación de datos por tipo
        self._mostrar_datos_handlers: Dict[type, Callable[[Any], None]] = {
            Pino: self._mostrar_datos_pino,
            Olivo: self._mostrar_datos_olivo,
            Lechuga: self._mostrar_datos_lechuga,
            Zanahoria: self._mostrar_datos_zanahoria,
        }

    # ===================== API pública =====================

    def absorber_agua(
        self,
        cultivo: Any,
        fecha: date,
        temperatura: float,
        humedad: float,
    ) -> int:
        tipo = type(cultivo)
        handler = self._absorber_agua_handlers.get(tipo)
        if handler is None:
            raise ValueError(f"Tipo de cultivo desconocido: {tipo}")
        return handler(cultivo, fecha, temperatura, humedad)

    def mostrar_datos(self, cultivo: Any) -> None:
        tipo = type(cultivo)
        handler = self._mostrar_datos_handlers.get(tipo)
        if handler is None:
            raise ValueError(f"Tipo de cultivo desconocido: {tipo}")
        handler(cultivo)

    # =================== Handlers (servicios) ===================

    def _absorber_agua_pino(self, cultivo: Pino, fecha: date, temperatura: float, humedad: float) -> int:
        return self._pino_service.absorber_agua(cultivo, fecha, temperatura, humedad)

    def _absorber_agua_olivo(self, cultivo: Olivo, fecha: date, temperatura: float, humedad: float) -> int:
        return self._olivo_service.absorber_agua(cultivo, fecha, temperatura, humedad)

    def _absorber_agua_lechuga(self, cultivo: Lechuga, fecha: date, temperatura: float, humedad: float) -> int:
        return self._lechuga_service.absorber_agua(cultivo, fecha, temperatura, humedad)

    def _absorber_agua_zanahoria(self, cultivo: Zanahoria, fecha: date, temperatura: float, humedad: float) -> int:
        return self._zanahoria_service.absorber_agua(cultivo, fecha, temperatura, humedad)

    # =================== Handlers (presentación) ===================

    def _mostrar_datos_pino(self, c: Pino) -> None:
        print(f"Cultivo: {getattr(c, 'nombre', 'Pino')}")
        print(f"Superficie: {SUPERFICIE_PINO} m²")
        print(f"Agua almacenada: {getattr(c, 'agua_l', 0)} L")
        print(f"ID: {getattr(c, 'id', '-')}")
        print(f"Altura: {getattr(c, 'altura_m', 0.0)} m")
        variedad = getattr(c, "variedad", None)
        if variedad is not None:
            print(f"Variedad: {variedad}")
        print()

    def _mostrar_datos_olivo(self, c: Olivo) -> None:
        print(f"Cultivo: {getattr(c, 'nombre', 'Olivo')}")
        print(f"Superficie: {SUPERFICIE_OLIVO} m²")
        print(f"Agua almacenada: {getattr(c, 'agua_l', 0)} L")
        print(f"ID: {getattr(c, 'id', '-')}")
        print(f"Altura: {getattr(c, 'altura_m', 0.0)} m")
        print(f"Tipo de aceituna: {getattr(c, 'tipo_aceituna', '-')}")
        print()

    def _mostrar_datos_lechuga(self, c: Lechuga) -> None:
        print(f"Cultivo: {getattr(c, 'nombre', 'Lechuga')}")
        print(f"Superficie: {SUPERFICIE_LECHUGA} m²")
        print(f"Agua almacenada: {getattr(c, 'agua_l', 0)} L")
        print(f"Invernadero: {getattr(c, 'invernadero', True)}")
        print(f"Variedad: {getattr(c, 'variedad', 'Crespa')}")
        print()

    def _mostrar_datos_zanahoria(self, c: Zanahoria) -> None:
        print(f"Cultivo: {getattr(c, 'nombre', 'Zanahoria')}")
        print(f"Superficie: {SUPERFICIE_ZANAHORIA} m²")
        print(f"Agua almacenada: {getattr(c, 'agua_l', 0)} L")
        print(f"Invernadero: {getattr(c, 'invernadero', False)}")
        print(f"Tipo: {'Baby carrot' if getattr(c, 'es_baby', False) else 'Regular'}")
        print()
