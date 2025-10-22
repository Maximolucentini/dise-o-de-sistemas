"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 7
"""

# ================================================================================
# ARCHIVO 1/7: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/7: cultivo_service.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/cultivo_service.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/7: cultivo_service_registry.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/cultivo_service_registry.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 4/7: lechuga_service.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/lechuga_service.py
# ================================================================================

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
    AGUA_INICIAL_LECHUGA, ABSORCION_CONSTANTE_HORTALIZA,
)


class LechugaService(CultivoService):
    """US-006: Plantar Lechugas (en invernadero) + Strategy (constante)."""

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

    def plantar(self, plantacion, cantidad: int, variedad: str | None = None) -> List[Lechuga]:
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError("La cantidad de lechugas debe ser un entero positivo")

        ocupada = self._superficie_ocupada(plantacion)
        disponible = plantacion.superficie_m2 - ocupada
        requerida = float(cantidad) * SUPERFICIE_LECHUGA
        if requerida > disponible:
            raise SuperficieInsuficienteException(
                superficie_plantacion=ocupada + requerida,
                superficie_tierra=plantacion.superficie_m2,
            )

        var = (variedad or "Crespa").strip()
        sembradas: List[Lechuga] = []
        for _ in range(cantidad):
            l: Lechuga = CultivoFactory.crear_cultivo("Lechuga")
            l.variedad = var
            l.invernadero = True
            l.agua_l = AGUA_INICIAL_LECHUGA
            sembradas.append(l)
            plantacion.cultivos.append(l)

        return sembradas


# ================================================================================
# ARCHIVO 5/7: olivo_service.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/olivo_service.py
# ================================================================================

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



# ================================================================================
# ARCHIVO 6/7: pino_service.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/pino_service.py
# ================================================================================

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



# ================================================================================
# ARCHIVO 7/7: zanahoria_service.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/zanahoria_service.py
# ================================================================================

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



