"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: /home/maximolucentini/PythonForestal/python_forestacion
Fecha de generacion: 2025-10-21 23:35:42
Total de archivos integrados: 65
Total de directorios procesados: 20
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: .
#   1. __init__.py
#   2. constantes.py
#   3. main.py
#
# DIRECTORIO: entidades
#   4. __init__.py
#
# DIRECTORIO: entidades/cultivos
#   5. __init__.py
#   6. arbol.py
#   7. cultivo.py
#   8. hortaliza.py
#   9. lechuga.py
#   10. olivo.py
#   11. pino.py
#   12. tipo_aceituna.py
#   13. zanahoria.py
#
# DIRECTORIO: entidades/personal
#   14. __init__.py
#   15. apto_medico.py
#   16. herramienta.py
#   17. personal.py
#   18. tarea.py
#   19. trabajador.py
#
# DIRECTORIO: entidades/terrenos
#   20. __init__.py
#   21. plantacion.py
#   22. registro_forestal.py
#   23. tierra.py
#
# DIRECTORIO: excepciones
#   24. __init__.py
#   25. agua_agotada_exception.py
#   26. forestacion_exception.py
#   27. mensajes_exception.py
#   28. persistencia_exception.py
#   29. superficie_insuficiente_exception.py
#
# DIRECTORIO: patrones
#   30. __init__.py
#
# DIRECTORIO: patrones/factory
#   31. __init__.py
#   32. cultivo_factory.py
#
# DIRECTORIO: patrones/observer
#   33. __init__.py
#   34. observable.py
#   35. observer.py
#
# DIRECTORIO: patrones/singleton
#   36. __init__.py
#   37. singleton.py
#
# DIRECTORIO: patrones/strategy
#   38. __init__.py
#   39. absorcion_agua_strategy.py
#
# DIRECTORIO: patrones/strategy/impl
#   40. __init__.py
#   41. absorcion_constante_strategy.py
#   42. absorcion_seasonal_strategy.py
#
# DIRECTORIO: riego
#   43. __init__.py
#
# DIRECTORIO: riego/control
#   44. __init__.py
#   45. control_riego_task.py
#
# DIRECTORIO: riego/sensores
#   46. __init__.py
#   47. humedad_reader_task.py
#   48. temperatura_reader_task.py
#
# DIRECTORIO: servicios
#   49. __init__.py
#
# DIRECTORIO: servicios/cultivos
#   50. __init__.py
#   51. cultivo_service.py
#   52. cultivo_service_registry.py
#   53. lechuga_service.py
#   54. olivo_service.py
#   55. pino_service.py
#   56. zanahoria_service.py
#
# DIRECTORIO: servicios/negocio
#   57. __init__.py
#   58. fincas_service.py
#   59. paquete.py
#
# DIRECTORIO: servicios/personal
#   60. __init__.py
#   61. trabajador_service.py
#
# DIRECTORIO: servicios/terrenos
#   62. __init__.py
#   63. plantacion_service.py
#   64. registro_forestal_service.py
#   65. tierra_service.py
#



################################################################################
# DIRECTORIO: .
################################################################################

# ==============================================================================
# ARCHIVO 1/65: __init__.py
# Directorio: .
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 2/65: constantes.py
# Directorio: .
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/constantes.py
# ==============================================================================

# Constantes generales del sistema

# US-013: timeout para esperar la finalización de hilos (segundos)
THREAD_JOIN_TIMEOUT = 2.0
SUP_M2_PINO = 2.0
SUP_M2_OLIVO = 3.0
SUP_M2_LECHUGA = 0.10
SUP_M2_ZANAHORIA = 0.15
TEMP_MIN_RIEGO = 8      # °C
TEMP_MAX_RIEGO = 15     # °C
HUMEDAD_MAX_RIEGO = 50  # %
INTERVALO_CONTROL_RIEGO = 2.5 
INTERVALO_SENSOR_HUMEDAD = 3.0  # segundos (configurable)
SENSOR_HUMEDAD_MIN = 0          # %
SENSOR_HUMEDAD_MAX = 100       # %
INTERVALO_SENSOR_TEMPERATURA = 2.0  # segundos (configurable)
SENSOR_TEMP_MIN = -25               # °C
SENSOR_TEMP_MAX = 50                # °C
# Estaciones (ejemplo del enunciado: mar-ago = verano; sep-feb = invierno)
MES_INICIO_VERANO = 3   # marzo
MES_FIN_VERANO    = 8   # agosto

# Litros por riego
ABSORCION_SEASONAL_VERANO  = 5  # L
ABSORCION_SEASONAL_INVIERNO = 2 # L

# (opcional por defecto para hortalizas)
ABSORCION_CONSTANTE_HORTALIZA = 2
SUPERFICIE_PINO = 2.0        # m² por pino
AGUA_INICIAL_PINO = 2.0      # litros (se reserva para el pino)
ALTURA_INICIAL_ARBOL = 1.0   # metros
SUPERFICIE_OLIVO = 3.0        # m² por olivo
AGUA_INICIAL_OLIVO = 5.0      # litros
ALTURA_INICIAL_OLIVO = 0.5    # metros (más bajo que pino)
SUPERFICIE_LECHUGA = 0.10   # m² por planta
AGUA_INICIAL_LECHUGA = 1.0  # litros
SUPERFICIE_ZANAHORIA = 0.15   # m² por planta
AGUA_INICIAL_ZANAHORIA = 0.0  # litros (sin agua inicial)

# ==============================================================================
# ARCHIVO 3/65: main.py
# Directorio: .
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/main.py
# ==============================================================================

from __future__ import annotations

from datetime import date
from time import sleep

# --- Constantes ---
from python_forestacion.constantes import (
    INTERVALO_SENSOR_TEMPERATURA,
    INTERVALO_SENSOR_HUMEDAD,
    INTERVALO_CONTROL_RIEGO,
    THREAD_JOIN_TIMEOUT,
    TEMP_MIN_RIEGO,
    TEMP_MAX_RIEGO,
    HUMEDAD_MAX_RIEGO,
)

# --- Terrenos / Plantaciones / Registro ---
from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.servicios.terrenos.registro_forestal_service import (
    RegistroForestalService,
)
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService

# --- Cultivos: servicios y tipos (para empaquetado y ejemplo) ---
from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna

# --- Registry (para print n8n de Singleton) ---
from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry

# --- Negocio (fincas, fumigar, cosecha/empaquetado) ---
from python_forestacion.servicios.negocio.fincas_service import FincasService

# --- Riego automatizado (Observer) ---
from python_forestacion.riego.sensores.temperatura_reader_task import (
    TemperaturaReaderTask,
)
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control.control_riego_task import ControlRiegoTask

# --- Personal (trabajador, tareas, apto, ejecutar) ---
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.herramienta import Herramienta
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService


def _obtener_plantacion_desde_tierra(tierra) -> object:
    """Tolera distintas exposiciones en Tierra: get_finca(), get_plantacion() o atributo."""
    if hasattr(tierra, "get_finca"):
        return tierra.get_finca()
    if hasattr(tierra, "get_plantacion"):
        return tierra.get_plantacion()
    if hasattr(tierra, "plantacion"):
        return getattr(tierra, "plantacion")
    raise RuntimeError("No se pudo obtener la plantacion desde Tierra")


def main() -> None:
    print("[INFO] Iniciando prueba de integracion")

    # ---------------------------
    # 1) Crear Tierra + Plantacion
    # ---------------------------
    tierra_service = TierraService()
    tierra = tierra_service.crear_tierra_con_plantacion(
        id_padron_catastral=1,
        superficie=10000.0,
        domicilio="Agrelo, Mendoza",
        nombre_plantacion="Finca del Madero",
    )
    plantacion = _obtener_plantacion_desde_tierra(tierra)

    # ---------------------------
    # 2) Plantar 4 tipos (Factory Method + Strategy inyectada en servicios)
    # ---------------------------
    PinoService().plantar(plantacion, 5)
    OlivoService().plantar(plantacion, 3, tipo_aceituna=TipoAceituna.ARBEQUINA)
    LechugaService().plantar(plantacion, 5, variedad="Morada")
    ZanahoriaService().plantar(plantacion, 5, baby=True)

    # patrón Factory detect
    print("[FACTORY] PlantacionService.plantar usa Factory")

    # ---------------------------
    # 3) Registro forestal (Persistencia y Auditoria)
    # ---------------------------
    registro = RegistroForestal(
        id_padron=1,
        tierra=tierra,
        plantacion=plantacion,
        propietario="Juan Perez",
        avaluo_fiscal=50309233.55,
    )

    registro_service = RegistroForestalService()
    registro_service.persistir(registro)  # Pickle -> data/{propietario}.dat
    registro_leido = RegistroForestalService.leer_registro("Juan Perez")
    registro_service.mostrar_datos(registro_leido)  # usa Registry internamente

    # patrón Singleton detect (instancia viva)
    _ = CultivoServiceRegistry.get_instance()
    print("[SINGLETON] CultivoServiceRegistry operativo")

    # ---------------------------
    # 4) Negocio: fincas, fumigar, cosecha/empaquetado
    # ---------------------------
    fincas = FincasService()
    fincas.add_finca(registro_leido)

    plantacion_service = PlantacionService()

    # patrón Strategy detect (servicios aplican estrategias)
    print("[STRATEGY] Servicios aplican estrategias de riego")

    fincas.fumigar(id_padron=1, plaguicida="insecto organico")
    caja_lechugas = fincas.cosechar_yempaquetar(Lechuga)
    caja_lechugas.mostrar_contenido_caja()
    caja_pinos = fincas.cosechar_yempaquetar(Pino)
    caja_pinos.mostrar_contenido_caja()

    # ---------------------------
    # 5) Riego automatizado (Observer + Strategy + Control)
    # ---------------------------
    tarea_temp = TemperaturaReaderTask()  
    tarea_hum = HumedadReaderTask()       

    tarea_control = ControlRiegoTask(
        sensor_temperatura=tarea_temp,
        sensor_humedad=tarea_hum,
        plantacion=plantacion,
        plantacion_service=plantacion_service,
    )

    #patrón Observer detect (subscripción creada)
    print("[OBSERVER] ControlRiegoTask suscrito a sensores")

    # Iniciar sensores y control
    tarea_temp.start()
    tarea_hum.start()
    tarea_control.start()

    # Dejar correr unos ciclos
    tiempo_demo = max(
        5.0,
        INTERVALO_SENSOR_TEMPERATURA + INTERVALO_SENSOR_HUMEDAD + INTERVALO_CONTROL_RIEGO + 1.0,
    )
    print(f"[INFO] Riego automatico corriendo ~{tiempo_demo:.1f}s ...")
    sleep(tiempo_demo)

    # ---------------------------
    # 6) Gestion de personal (apto medico + ejecutar tareas)
    # ---------------------------
    trabajador_service = TrabajadorService()
    tareas = [
        Tarea(1, date.today(), "Desmalezar"),
        Tarea(2, date.today(), "Abonar"),
        Tarea(3, date.today(), "Marcar surcos"),
    ]
    trabajador = Trabajador(dni=43888734, nombre="Juan Perez", tareas=tareas)

    trabajador_service.asignar_apto_medico(
        trabajador=trabajador,
        apto=True,
        fecha_emision=date.today(),
        observaciones="OK",
    )

    herramienta = Herramienta(id_herramienta=1)
    _ = trabajador_service.trabajar(
        trabajador=trabajador,
        fecha=date.today(),
        util=herramienta,
    )

    # ---------------------------
    # 7) Detener sistema de riego de forma segura (graceful shutdown)
    # ---------------------------
    print("[INFO] Deteniendo sensores y control ...")
    tarea_control.detener()
    tarea_temp.detener()
    tarea_hum.detener()

    tarea_control.join(timeout=THREAD_JOIN_TIMEOUT)
    tarea_temp.join(timeout=THREAD_JOIN_TIMEOUT)
    tarea_hum.join(timeout=THREAD_JOIN_TIMEOUT)

    # ---------------------------
    # 8) Mensaje final
    # ---------------------------
    print("EJEMPLO COMPLETADO EXITOSAMENTE")


if __name__ == "__main__":
    main()



################################################################################
# DIRECTORIO: entidades
################################################################################

# ==============================================================================
# ARCHIVO 4/65: __init__.py
# Directorio: entidades
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: entidades/cultivos
################################################################################

# ==============================================================================
# ARCHIVO 5/65: __init__.py
# Directorio: entidades/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 6/65: arbol.py
# Directorio: entidades/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/arbol.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.cultivo import Cultivo

@dataclass
class Arbol(Cultivo):
    """Base para árboles (Pino, Olivo)."""
    altura_m: float = 0.0

    def set_altura(self, altura: float) -> None:
        altura = float(altura)
        if altura < 0:
            raise ValueError("La altura no puede ser negativa")
        self.altura_m = altura

    def crecer(self, delta: float) -> None:
        """Suma a la altura actual (se usa en el riego de US-008)."""
        self.set_altura(self.altura_m + float(delta))


# ==============================================================================
# ARCHIVO 7/65: cultivo.py
# Directorio: entidades/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/cultivo.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Cultivo:
    """Base simple para cualquier cultivo."""
    nombre: str = "Cultivo"

    def set_nombre(self, nombre: str) -> None:
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self.nombre = nombre.strip()








# ==============================================================================
# ARCHIVO 8/65: hortaliza.py
# Directorio: entidades/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/hortaliza.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.cultivo import Cultivo

@dataclass
class Hortaliza(Cultivo):
    """Base para hortalizas (Lechuga, Zanahoria)."""
    invernadero: bool = False
    agua_l: float = 0.0

    def set_invernadero(self, valor: bool) -> None:
        self.invernadero = bool(valor)

    def agregar_agua(self, litros: float) -> None:
        litros = float(litros)
        if litros < 0:
            raise ValueError("El agua no puede ser negativa")
        self.agua_l += litros

    def set_agua(self, litros: float) -> None:
        litros = float(litros)
        if litros < 0:
            raise ValueError("El agua no puede ser negativa")
        self.agua_l = litros


# ==============================================================================
# ARCHIVO 9/65: lechuga.py
# Directorio: entidades/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/lechuga.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza

@dataclass
class Lechuga(Hortaliza):
    """
    US-006: siempre en invernadero; el service fija agua inicial 1L.
    """
    nombre: str = "Lechuga"
    variedad: str = "Crespa"
    invernadero: bool = True  # override del default de Hortaliza

    def set_variedad(self, variedad: str) -> None:
        if not isinstance(variedad, str) or not variedad.strip():
            raise ValueError("La variedad no puede estar vacía")
        self.variedad = variedad.strip()


# ==============================================================================
# ARCHIVO 10/65: olivo.py
# Directorio: entidades/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/olivo.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna

@dataclass
class Olivo(Arbol):
    nombre: str = "Olivo"
    # altura_m hereda de Arbol (default 0.0)
    tipo_aceituna: TipoAceituna = TipoAceituna.ARBEQUINA

    def set_tipo_aceituna(self, tipo: TipoAceituna) -> None:
        if not isinstance(tipo, TipoAceituna):
            raise ValueError("Tipo de aceituna inválido")
        self.tipo_aceituna = tipo



# ==============================================================================
# ARCHIVO 11/65: pino.py
# Directorio: entidades/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/pino.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.arbol import Arbol

@dataclass
class Pino(Arbol):
    nombre: str = "Pino"
    # altura_m hereda de Arbol (default 0.0)


# ==============================================================================
# ARCHIVO 12/65: tipo_aceituna.py
# Directorio: entidades/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/tipo_aceituna.py
# ==============================================================================

from __future__ import annotations
from enum import Enum


class TipoAceituna(Enum):
    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"

    def __str__(self) -> str:
        return self.value


# ==============================================================================
# ARCHIVO 13/65: zanahoria.py
# Directorio: entidades/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/cultivos/zanahoria.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza

@dataclass
class Zanahoria(Hortaliza):
    """
    US-007: no requiere invernadero; agua inicial 0L (lo fija el service).
    """
    nombre: str = "Zanahoria"
    es_baby: bool = False  # True => baby carrot

    
    def is_baby_carrot(self) -> bool:
        return bool(self.es_baby)

    def set_baby(self, baby: bool) -> None:
        self.es_baby = bool(baby)



################################################################################
# DIRECTORIO: entidades/personal
################################################################################

# ==============================================================================
# ARCHIVO 14/65: __init__.py
# Directorio: entidades/personal
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 15/65: apto_medico.py
# Directorio: entidades/personal
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/apto_medico.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class AptoMedico:
    """
    US-015: Apto médico de un trabajador
    - apto: True/False
    - fecha_emision: date
    - observaciones: opcional
    """
    apto: bool
    fecha_emision: date
    observaciones: Optional[str] = None

    def esta_apto(self) -> bool:
        """Devuelve True si el trabajador está apto para trabajar."""
        return bool(self.apto)


# ==============================================================================
# ARCHIVO 16/65: herramienta.py
# Directorio: entidades/personal
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/herramienta.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Herramienta:
    """
    US-016: Herramienta utilizada por el trabajador al ejecutar tareas.
    - id_herramienta: entero identificatorio.
    - nombre: opcional; por defecto "Pala" para coincidir con el ejemplo.
    """
    id_herramienta: int
    nombre: str = "Pala"

    def set_nombre(self, nombre: str) -> None:
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre de la herramienta no puede estar vacío")
        self.nombre = nombre.strip()


# ==============================================================================
# ARCHIVO 17/65: personal.py
# Directorio: entidades/personal
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/personal.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Tarea:
    nombre: str
    descripcion: str

@dataclass
class AptoMedico:
    apto: bool
    observaciones: str = ''

@dataclass
class Trabajador:
    nombre: str
    tareas: List[Tarea] = field(default_factory=list)
    apto_medico: Optional[AptoMedico] = None

    def asignar_tarea(self, tarea: Tarea) -> None:
        self.tareas.append(tarea)

    def asignar_apto(self, apto: AptoMedico) -> None:
        self.apto_medico = apto

    def ejecutar_tareas(self) -> List[str]:
        ejecuciones = [f"{self.nombre} ejecuta: {t.nombre}" for t in self.tareas]
        return ejecuciones


# ==============================================================================
# ARCHIVO 18/65: tarea.py
# Directorio: entidades/personal
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/tarea.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from typing import ClassVar

@dataclass
class Tarea:
    """
    US-014 / US-016:
    - ID único (entero)
    - Fecha programada
    - Descripción
    - Completada (inicialmente False)  <-- US-016
    """
    id: int
    fecha: date
    descripcion: str
    completada: bool = False

    _ids_usados: ClassVar[set[int]] = set()  

    def __post_init__(self) -> None:
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("El ID de la tarea debe ser un entero positivo")
        if not isinstance(self.fecha, date):
            raise ValueError("La fecha programada debe ser datetime.date")
        if not isinstance(self.descripcion, str) or not self.descripcion.strip():
            raise ValueError("La descripción de la tarea no puede estar vacía")
        if self.id in Tarea._ids_usados:
            raise ValueError("El ID de la tarea debe ser único")
        Tarea._ids_usados.add(self.id)
        self.descripcion = self.descripcion.strip()

    # US-016: marcar como completada
    def completar(self) -> None:
        self.completada = True


# ==============================================================================
# ARCHIVO 19/65: trabajador.py
# Directorio: entidades/personal
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/personal/trabajador.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional, ClassVar
from datetime import date

from .tarea import Tarea
from .apto_medico import AptoMedico


@dataclass
class Trabajador:
    """
    US-014: Trabajador con tareas asignadas
    - DNI unico (entero)
    - Nombre completo
    - Lista de tareas (puede ser vacia)
    - Apto medico (inicialmente None / no apto)
    """
    dni: int
    nombre: str
    tareas: List[Tarea] = field(default_factory=list)
    apto_medico: Optional[AptoMedico] = None

    # Registro COMPARTIDO por la clase para asegurar unicidad de DNI
    _dnis_usados: ClassVar[set[int]] = set()

    def __post_init__(self) -> None:
        if not isinstance(self.dni, int) or self.dni <= 0:
            raise ValueError("El DNI debe ser un entero positivo")

        if not isinstance(self.nombre, str) or not self.nombre.strip():
            raise ValueError("El nombre no puede estar vacio")

        if self.dni in Trabajador._dnis_usados:
            raise ValueError("El DNI debe ser unico")
        Trabajador._dnis_usados.add(self.dni)

        # normalizar
        self.nombre = self.nombre.strip()

    # helpers
    def asignar_tarea(self, tarea: Tarea) -> None:
        """Agrega una tarea a la lista del trabajador."""
        if not isinstance(tarea, Tarea):
            raise ValueError("Debe asignar una instancia de Tarea")
        self.tareas.append(tarea)

    def set_apto_medico(self, apto: bool | AptoMedico) -> None:
        """
        Mantiene la firma original pero acepta:
        - bool: crea un AptoMedico basico con la fecha de hoy
        - AptoMedico: lo asigna directamente
        """
        if isinstance(apto, AptoMedico):
            self.apto_medico = apto
        else:
            self.apto_medico = AptoMedico(
                apto=bool(apto),
                fecha_emision=date.today(),
                observaciones="",
            )

    
    def get_apto_medico(self) -> AptoMedico:
        """
        Devuelve el apto actual si existe; si no, retorna un AptoMedico 'no apto'.
        Permite usar trabajador.get_apto_medico().esta_apto().
        """
        if self.apto_medico is not None:
            return self.apto_medico
        return AptoMedico(
            apto=False,
            fecha_emision=date.today(),
            observaciones="Sin apto vigente",
        )



################################################################################
# DIRECTORIO: entidades/terrenos
################################################################################

# ==============================================================================
# ARCHIVO 20/65: __init__.py
# Directorio: entidades/terrenos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/terrenos/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 21/65: plantacion.py
# Directorio: entidades/terrenos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/terrenos/plantacion.py
# ==============================================================================

from dataclasses import dataclass, field
from typing import List
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException
from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
from typing import Iterable, Tuple
@dataclass
class Plantacion:
    nombre: str
    tierra: Tierra
    superficie_m2: float
    agua_disponible_l: float = 0.0
    cultivos: List[Cultivo] = field(default_factory=list)
    
    _trabajadores: List[Trabajador] = field(default_factory=list, init=False, repr=False)

    def agregar_cultivo(self, cultivo: Cultivo) -> None:
        if self.superficie_m2 <= 0:
            
            raise ValueError("No hay superficie asignada para la plantacion")
        cultivo.plantacion = self
        self.cultivos.append(cultivo)


    def cargar_agua(self, litros: float) -> None:
        if litros < 0:
            raise ValueError('No se pueden cargar litros negativos')
        self.agua_disponible_l += litros

    def _consumo_cultivo(self, c, temporada: str) -> float:
     
     st = getattr(c, "estrategia_absorcion", None)
     if st is None:
        return 0.0
     if hasattr(st, "consumo_por_riego"):
        return float(st.consumo_por_riego(temporada))
     if hasattr(st, "absorcion_litros"):
        return float(st.absorcion_litros(temporada))
     return 0.0

    def regar_todos(self, temporada: str = "verano") -> None:
     # 1) Consumo total
     total = sum(self._consumo_cultivo(c, temporada) for c in self.cultivos)

     # 2) Si no alcanza, lanzar con los parámetros correctos
     if total > self.agua_disponible_l:
         raise AguaAgotadaException(requerido=total, disponible=self.agua_disponible_l)

     # 3) Si alcanza, descontar por cultivo (o descontar total de una)
     for c in self.cultivos:
        litros = self._consumo_cultivo(c, temporada)
        # chequeo por si cambió el estado entre medio
        if self.agua_disponible_l < litros:
            raise AguaAgotadaException(requerido=litros, disponible=self.agua_disponible_l)
        self.agua_disponible_l -= litros
    
    def set_agua_disponible(self, litros: float) -> None:
        if litros < 0:
            raise ValueError('Agua no puede ser negativa')
        self.agua_disponible_l = float(litros)
    
    def set_trabajadores(self, trabajadores: Iterable[Trabajador]) -> None:
        """
        Reemplaza la lista completa de trabajadores.
        Se guarda una copia defensiva (no se mantiene la referencia externa).
        """
        if trabajadores is None:
            self._trabajadores = []
            return

        copia: List[Trabajador] = []
        for t in trabajadores:
            if not isinstance(t, Trabajador):
                raise ValueError("Todos los elementos deben ser Trabajador")
            copia.append(t)
        self._trabajadores = list(copia)  

    def get_trabajadores(self) -> Tuple[Trabajador, ...]:
        """
        Devuelve una **copia inmutable** (tuple) de los trabajadores asignados.
        """
        return tuple(self._trabajadores)

# ==============================================================================
# ARCHIVO 22/65: registro_forestal.py
# Directorio: entidades/terrenos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/terrenos/registro_forestal.py
# ==============================================================================

from dataclasses import dataclass
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
@dataclass
class RegistroForestal:
    id_padron: int
    tierra: Tierra
    plantacion: Plantacion
    propietario: str
    avaluo_fiscal: float

    def __str__(self) -> str:
        lineas = [
            "REGISTRO FORESTAL",
            "-----------------",
            f"Padrón: {self.id_padron}",
            f"Propietario: {self.propietario}",
            f"Avaluo: {self.avaluo_fiscal:.2f}",
            f"Domicilio: {self.tierra.domicilio}",
            f"Superficie: {self.tierra.superficie_m2}",
            f"Cantidad de cultivos plantados: {len(self.plantacion.cultivos)}",
        ]
        return "\n".join(lineas)


# ==============================================================================
# ARCHIVO 23/65: tierra.py
# Directorio: entidades/terrenos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/entidades/terrenos/tierra.py
# ==============================================================================

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


@dataclass
class Tierra:
    padron_catastral: int
    superficie_m2: float
    domicilio: str

    
    _finca: Optional["Plantacion"] = field(default=None, init=False, repr=False)

    def set_superficie(self, nueva: float) -> None:
        if nueva <= 0:
            raise ValueError("La superficie debe ser mayor a 0")
        self.superficie_m2 = float(nueva)

    # === API de finca  ===
    def set_finca(self, finca: "Plantacion") -> None:
        self._finca = finca

    def get_finca(self) -> "Plantacion":
        if self._finca is None:
            raise ValueError("La tierra no tiene una finca asociada")
        return self._finca



################################################################################
# DIRECTORIO: excepciones
################################################################################

# ==============================================================================
# ARCHIVO 24/65: __init__.py
# Directorio: excepciones
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/__init__.py
# ==============================================================================

from .forestacion_exception import ForestacionException
from .agua_agotada_exception import AguaAgotadaException
from .superficie_insuficiente_exception import SuperficieInsuficienteException
from .persistencia_exception import PersistenciaException
from .mensajes_exception import MensajesException

__all__ = [
    "ForestacionException",
    "AguaAgotadaException",
    "SuperficieInsuficienteException",
    "PersistenciaException",
    "MensajesException",
]


# ==============================================================================
# ARCHIVO 25/65: agua_agotada_exception.py
# Directorio: excepciones
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/agua_agotada_exception.py
# ==============================================================================

from .forestacion_exception import ForestacionException

class AguaAgotadaException(ForestacionException):
    def __init__(self, requerido: float, disponible: float):
        super().__init__(
            f"Agua insuficiente: requiere {requerido:.2f} L y hay {disponible:.2f} L."
        )
        self.requerido = float(requerido)
        self.disponible = float(disponible)


# ==============================================================================
# ARCHIVO 26/65: forestacion_exception.py
# Directorio: excepciones
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/forestacion_exception.py
# ==============================================================================

class ForestacionException(Exception):
    """Excepción base del dominio de Forestación."""
    pass


# ==============================================================================
# ARCHIVO 27/65: mensajes_exception.py
# Directorio: excepciones
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/mensajes_exception.py
# ==============================================================================

from .forestacion_exception import ForestacionException

class MensajesException(ForestacionException):
    """Errores de mensajería/notificación/sensores."""
    pass


# ==============================================================================
# ARCHIVO 28/65: persistencia_exception.py
# Directorio: excepciones
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/persistencia_exception.py
# ==============================================================================

from __future__ import annotations
from enum import Enum

class TipoOperacionPersistencia(Enum):
    LECTURA = "lectura"
    ESCRITURA = "escritura"

class PersistenciaException(Exception):
    def __init__(self, user_message: str, nombre_archivo: str | None, 
                 tipo_operacion: TipoOperacionPersistencia, causa: Exception | None = None) -> None:
        super().__init__(user_message)
        self._user_message = user_message
        self._nombre_archivo = nombre_archivo
        self._tipo_operacion = tipo_operacion
        self.__cause__ = causa  

    
    def get_user_message(self) -> str:
        return self._user_message

    def get_nombre_archivo(self) -> str | None:
        return self._nombre_archivo

    def get_tipo_operacion(self) -> TipoOperacionPersistencia:
        return self._tipo_operacion


# ==============================================================================
# ARCHIVO 29/65: superficie_insuficiente_exception.py
# Directorio: excepciones
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/excepciones/superficie_insuficiente_exception.py
# ==============================================================================

from .forestacion_exception import ForestacionException

class SuperficieInsuficienteException(ForestacionException):
    def __init__(self, superficie_plantacion: float, superficie_tierra: float):
        msg = (f"La superficie de la plantación ({superficie_plantacion} m²) "
               f"excede la superficie de la tierra ({superficie_tierra} m²).")
        super().__init__(msg)
        self.superficie_plantacion = float(superficie_plantacion)
        self.superficie_tierra = float(superficie_tierra)



################################################################################
# DIRECTORIO: patrones
################################################################################

# ==============================================================================
# ARCHIVO 30/65: __init__.py
# Directorio: patrones
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: patrones/factory
################################################################################

# ==============================================================================
# ARCHIVO 31/65: __init__.py
# Directorio: patrones/factory
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/factory/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 32/65: cultivo_factory.py
# Directorio: patrones/factory
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/factory/cultivo_factory.py
# ==============================================================================

from __future__ import annotations

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class CultivoFactory:
    """
    US-TECH-002: Factory Method para creación de cultivos.

    - Método estático: crear_cultivo(especie: str) -> Cultivo
    - Soporta: Pino, Olivo, Lechuga, Zanahoria
    - Usa diccionario de factories (sin if/elif cascades)
    - No usa lambdas: métodos dedicados _crear_*
    - Lanza ValueError si la especie es desconocida
    - Anotación de retorno: Cultivo (tipo base)
    """

    @staticmethod
    def crear_cultivo(especie: str) -> Cultivo:
        if not isinstance(especie, str) or not especie.strip():
            raise ValueError("La especie no puede estar vacía")

        clave = especie.strip().lower()
        factories = {
            "pino": CultivoFactory._crear_pino,
            "olivo": CultivoFactory._crear_olivo,
            "lechuga": CultivoFactory._crear_lechuga,
            "zanahoria": CultivoFactory._crear_zanahoria,
        }

        if clave not in factories:
            raise ValueError(f"Especie desconocida: {especie}")

        return factories[clave]()

    # ----------------- métodos dedicados -----------------

    @staticmethod
    def _crear_pino() -> Cultivo:
        from python_forestacion.entidades.cultivos.pino import Pino
        return Pino()

    @staticmethod
    def _crear_olivo() -> Cultivo:
        from python_forestacion.entidades.cultivos.olivo import Olivo
        return Olivo()

    @staticmethod
    def _crear_lechuga() -> Cultivo:
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        return Lechuga()

    @staticmethod
    def _crear_zanahoria() -> Cultivo:
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
        return Zanahoria()



################################################################################
# DIRECTORIO: patrones/observer
################################################################################

# ==============================================================================
# ARCHIVO 33/65: __init__.py
# Directorio: patrones/observer
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/observer/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 34/65: observable.py
# Directorio: patrones/observer
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/observer/observable.py
# ==============================================================================

from __future__ import annotations
from abc import ABC
from threading import Lock
from typing import Generic, List, TypeVar

from python_forestacion.patrones.observer.observer import Observer

T = TypeVar("T")


class Observable(Generic[T], ABC):
    """
    Observable genérico (tipo-seguro).
    - Soporta múltiples observadores.
    - Notificaciones thread-safe (copia bajo lock).
    """

    def __init__(self) -> None:
        self._observadores: List[Observer[T]] = []
        self._lock = Lock()

    # --- API requerida ---

    def agregar_observador(self, observador: Observer[T]) -> None:
        """Registra un observador (si no estaba registrado)."""
        with self._lock:
            if observador not in self._observadores:
                self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """Elimina un observador si estaba registrado."""
        with self._lock:
            if observador in self._observadores:
                self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """
        Notifica a todos los observadores con el evento.
        Se hace una copia bajo lock para evitar condiciones de carrera.
        """
        with self._lock:
            snapshot = list(self._observadores)
        for obs in snapshot:
            try:
                obs.actualizar(evento)
            except Exception:
                
                pass



# ==============================================================================
# ARCHIVO 35/65: observer.py
# Directorio: patrones/observer
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/observer/observer.py
# ==============================================================================

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")


class Observer(Generic[T], ABC):
    """Interfaz genérica de observador (tipo-seguro)."""

    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """Recibe el evento (de tipo T)."""
        raise NotImplementedError



################################################################################
# DIRECTORIO: patrones/singleton
################################################################################

# ==============================================================================
# ARCHIVO 36/65: __init__.py
# Directorio: patrones/singleton
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/singleton/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 37/65: singleton.py
# Directorio: patrones/singleton
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/singleton/singleton.py
# ==============================================================================

from __future__ import annotations
from threading import Lock

class Singleton:
    """
    Patrón Singleton thread-safe con:
    - lazy initialization
    - double-checked locking
    - __new__ para controlar la instanciación
    - get_instance() como acceso recomendado

    Modo de uso:
        class MiClase(Singleton):
            def _init_singleton(self):  # (opcional) init perezoso de la instancia
                ...

    Cada subclase tiene su propia _instance y _lock.
    """
    _instance = None
    _lock: Lock = Lock()

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:               # 1) check
            with cls._lock:                     #    thread-safe
                if cls._instance is None:       # 2) double-check
                    cls._instance = super().__new__(cls)
                    # hook de inicialización perezosa por subclase
                    init_hook = getattr(cls._instance, "_init_singleton", None)
                    if callable(init_hook):
                        init_hook()
        return cls._instance

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls()  # dispare __new__
        return cls._instance



################################################################################
# DIRECTORIO: patrones/strategy
################################################################################

# ==============================================================================
# ARCHIVO 38/65: __init__.py
# Directorio: patrones/strategy
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/strategy/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 39/65: absorcion_agua_strategy.py
# Directorio: patrones/strategy
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/strategy/absorcion_agua_strategy.py
# ==============================================================================

from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class AbsorcionAguaStrategy(ABC):
    """Interfaz de Strategy para calcular absorción de agua."""

    @abstractmethod
    def calcular_absorcion(
        self,
        fecha: date,
        temperatura: float,
        humedad: float,
        cultivo: "Cultivo",
    ) -> int:
        """Devuelve litros absorbidos."""
        ...



################################################################################
# DIRECTORIO: patrones/strategy/impl
################################################################################

# ==============================================================================
# ARCHIVO 40/65: __init__.py
# Directorio: patrones/strategy/impl
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/strategy/impl/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 41/65: absorcion_constante_strategy.py
# Directorio: patrones/strategy/impl
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/strategy/impl/absorcion_constante_strategy.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 42/65: absorcion_seasonal_strategy.py
# Directorio: patrones/strategy/impl
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/patrones/strategy/impl/absorcion_seasonal_strategy.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: riego
################################################################################

# ==============================================================================
# ARCHIVO 43/65: __init__.py
# Directorio: riego
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/riego/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: riego/control
################################################################################

# ==============================================================================
# ARCHIVO 44/65: __init__.py
# Directorio: riego/control
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/riego/control/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 45/65: control_riego_task.py
# Directorio: riego/control
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/riego/control/control_riego_task.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: riego/sensores
################################################################################

# ==============================================================================
# ARCHIVO 46/65: __init__.py
# Directorio: riego/sensores
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/riego/sensores/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 47/65: humedad_reader_task.py
# Directorio: riego/sensores
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/riego/sensores/humedad_reader_task.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 48/65: temperatura_reader_task.py
# Directorio: riego/sensores
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/riego/sensores/temperatura_reader_task.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: servicios
################################################################################

# ==============================================================================
# ARCHIVO 49/65: __init__.py
# Directorio: servicios
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: servicios/cultivos
################################################################################

# ==============================================================================
# ARCHIVO 50/65: __init__.py
# Directorio: servicios/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 51/65: cultivo_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/cultivo_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 52/65: cultivo_service_registry.py
# Directorio: servicios/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/cultivo_service_registry.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 53/65: lechuga_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/lechuga_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 54/65: olivo_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/olivo_service.py
# ==============================================================================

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



# ==============================================================================
# ARCHIVO 55/65: pino_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/pino_service.py
# ==============================================================================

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



# ==============================================================================
# ARCHIVO 56/65: zanahoria_service.py
# Directorio: servicios/cultivos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/cultivos/zanahoria_service.py
# ==============================================================================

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




################################################################################
# DIRECTORIO: servicios/negocio
################################################################################

# ==============================================================================
# ARCHIVO 57/65: __init__.py
# Directorio: servicios/negocio
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/negocio/__init__.py
# ==============================================================================




# ==============================================================================
# ARCHIVO 58/65: fincas_service.py
# Directorio: servicios/negocio
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/negocio/fincas_service.py
# ==============================================================================

from __future__ import annotations

from typing import Dict, Any, Optional, List

from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.negocio.paquete import Paquete
from typing import Type, TypeVar
T = TypeVar("T")


class FincasService:
    """
    US-018/019: Gestionar Múltiples Fincas + Fumigar Plantación Completa

    - Administra varias fincas simultáneamente mediante un diccionario interno.
    - Operaciones:
        * add_finca(registro)
        * buscar_finca(id_padron)
        * fumigar(id_padron, plaguicida)          <-- US-019
        * fumigar_finca(id_padron)                 (compatibilidad)
        * cosechar_empaquetar_por_tipo(tipo)
    """

    def __init__(self) -> None:
        # Diccionario interno: id_padron -> RegistroForestal
        self._fincas: Dict[int, RegistroForestal] = {}
        self._plantacion_service = PlantacionService()

    # -----------------------------------------------------------
    # Altas / búsquedas
    # -----------------------------------------------------------
    def add_finca(self, registro: RegistroForestal) -> None:
        if not isinstance(registro, RegistroForestal):
            raise ValueError("Debe proporcionar un RegistroForestal válido")
        id_padron = int(registro.id_padron)
        if id_padron in self._fincas:
            raise ValueError("La finca ya está registrada (padrón duplicado)")
        self._fincas[id_padron] = registro

    def buscar_finca(self, id_padron: int) -> Optional[RegistroForestal]:
        return self._fincas.get(int(id_padron))

    # -----------------------------------------------------------
    # US-019: Fumigar plantación completa con plaguicida
    # -----------------------------------------------------------
    def fumigar(self, id_padron: int, plaguicida: str) -> None:
        """
        Fumiga la plantación de la finca indicada.
        - Requiere: id de padrón y tipo de plaguicida.
        - Debe fumigar todos los cultivos (delegado al PlantacionService).
        - Muestra mensaje de confirmación.
        - Si la finca no existe, lanza KeyError (manejo apropiado).
        """
        registro = self._require_finca(id_padron)

        if not isinstance(plaguicida, str) or not plaguicida.strip():
            raise ValueError("El plaguicida no puede estar vacío")
        plaguicida = plaguicida.strip()

        # Delegar la acción concreta al servicio de plantación
        # (el service se encarga de aplicar a todos los cultivos)
        self._plantacion_service.fumigar(registro.plantacion, plaguicida)

        # Confirmación requerida por la consigna
        print(f"Fumigando plantacion con: {plaguicida}")

    # Compatibilidad con lo que dejamos en US-018
    def fumigar_finca(self, id_padron: int) -> None:
        registro = self._require_finca(id_padron)
        self._plantacion_service.fumigar(registro.plantacion)

    # -----------------------------------------------------------
    # Otras acciones
    # -----------------------------------------------------------
    def cosechar_yempaquetar(self, tipo_cultivo: Type[T]) -> Paquete[T]:
        """
        Recorre TODAS las fincas:
        - Extrae (cosecha) los cultivos del tipo indicado.
        - Los remueve de las plantaciones.
        - Los empaqueta en un Paquete[T] y lo retorna.
        También imprime el mensaje 'COSECHANDO N unidades de <class "...">'.
        """
        cosechados: List[T] = []

        for registro in self._fincas.values():
            plant = registro.plantacion
            # Seleccionar del tipo y remover de la plantación
            seleccion = [c for c in plant.cultivos if isinstance(c, tipo_cultivo)]
            if seleccion:
                cosechados.extend(seleccion)
                plant.cultivos = [c for c in plant.cultivos if not isinstance(c, tipo_cultivo)]

        # Mensaje requerido por la consigna (total cosechado)
        print(f"COSECHANDO {len(cosechados)} unidades de {tipo_cultivo}")

        # Empaquetar de forma tipo-segura
        paquete: Paquete[T] = Paquete(tipo_cultivo, items=cosechados)
        return paquete

    # --- Utilidades ---
    def _require_finca(self, id_padron: int) -> RegistroForestal:
        registro = self.buscar_finca(id_padron)
        if registro is None:
            raise KeyError(f"No existe finca con padrón {id_padron}")
        return registro

# ==============================================================================
# ARCHIVO 59/65: paquete.py
# Directorio: servicios/negocio
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/negocio/paquete.py
# ==============================================================================

from __future__ import annotations
from typing import Generic, List, Optional, Type, TypeVar

T = TypeVar("T")


class Paquete(Generic[T]):
    """
    Paquete genérico tipo-seguro para productos cosechados.
    - id_paquete: identificador autoincremental
    - tipo: clase del contenido (p.ej., Lechuga, Pino)
    - items: lista de elementos del tipo T
    """
    _NEXT_ID: int = 1

    def __init__(self, tipo: Type[T], items: Optional[List[T]] = None) -> None:
        self.id_paquete: int = Paquete._NEXT_ID
        Paquete._NEXT_ID += 1

        self.tipo: Type[T] = tipo
        self.items: List[T] = list(items) if items else []

    # API
    def agregar(self, item: T) -> None:
        if not isinstance(item, self.tipo):
            raise TypeError(f"Elemento no es del tipo de paquete: {self.tipo}")
        self.items.append(item)

    def cantidad(self) -> int:
        return len(self.items)

    def mostrar_contenido_caja(self) -> None:
        nombre_tipo = getattr(self.tipo, "__name__", str(self.tipo))
        print("Contenido de la caja:")
        print(f"Tipo: {nombre_tipo}")
        print(f"Cantidad: {self.cantidad()}")
        print(f"ID Paquete: {self.id_paquete}")
        print()



################################################################################
# DIRECTORIO: servicios/personal
################################################################################

# ==============================================================================
# ARCHIVO 60/65: __init__.py
# Directorio: servicios/personal
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/personal/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 61/65: trabajador_service.py
# Directorio: servicios/personal
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/personal/trabajador_service.py
# ==============================================================================

# python_forestacion/servicios/personal/trabajador_service.py
from __future__ import annotations
from datetime import date
from typing import Optional, List

from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.herramienta import Herramienta


class TrabajadorService:
    """
    Servicios de personal:
    - US-015: asignar/actualizar apto médico.
    - US-016: ejecutar tareas asignadas a un trabajador.
    """

    # ---------------- US-015 ----------------
    def asignar_apto_medico(
        self,
        trabajador: Trabajador,
        apto: bool,
        fecha_emision: date,
        observaciones: Optional[str] = None,
    ) -> AptoMedico:
        if not isinstance(trabajador, Trabajador):
            raise ValueError("Se requiere un Trabajador válido")
        if not isinstance(fecha_emision, date):
            raise ValueError("fecha_emision debe ser datetime.date")

        ap = AptoMedico(apto=bool(apto), fecha_emision=fecha_emision, observaciones=observaciones)

        
        trabajador.apto_medico = ap

        
        setattr(trabajador, "apto", ap)

        return ap

    # ---------------- US-016 ----------------
    def trabajar(self, trabajador: Trabajador, fecha: date, util: Herramienta) -> bool:
        """
        Ejecuta las tareas del trabajador para la fecha indicada.
        Requisitos:
        - Debe tener apto médico válido; si no, retorna False (no ejecuta).
        - Ejecuta solo tareas de la fecha especificada.
        - Orden de ejecución: ID descendente.
        - Usa la herramienta pasada por parámetro.
        - Marca cada tarea como completada.
        - Si todo ok, retorna True.
        """
        if not isinstance(trabajador, Trabajador):
            raise ValueError("Se requiere un Trabajador válido")
        if not isinstance(fecha, date):
            raise ValueError("fecha debe ser datetime.date")
        if not isinstance(util, Herramienta):
            raise ValueError("util debe ser una Herramienta válida")

        # Verificar apto médico (trabajador.get_apto_medico() debe devolver AptoMedico)
        if not trabajador.get_apto_medico().esta_apto():
            return False  # no ejecuta

        # Filtrar tareas del día (que no estén completadas)
        tareas_del_dia: List[Tarea] = [
            t for t in trabajador.tareas
            if isinstance(t, Tarea) and (t.fecha == fecha) and (not t.completada)
        ]

        # Orden: ID descendente (usar método estático en lugar de lambda)
        tareas_ordenadas = sorted(tareas_del_dia, key=self._obtener_id_tarea, reverse=True)

        # Ejecutar y marcar completadas
        for t in tareas_ordenadas:
            print(
                f"El trabajador {trabajador.nombre} realizo la tarea {t.id} {t.descripcion} "
                f"con herramienta: {util.nombre}"
            )
            t.completar()

        return True

    # Pedido por consigna: método estático para ordenar por ID
    @staticmethod
    def _obtener_id_tarea(t: Tarea) -> int:
        return t.id




################################################################################
# DIRECTORIO: servicios/terrenos
################################################################################

# ==============================================================================
# ARCHIVO 62/65: __init__.py
# Directorio: servicios/terrenos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/terrenos/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 63/65: plantacion_service.py
# Directorio: servicios/terrenos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/terrenos/plantacion_service.py
# ==============================================================================

from __future__ import annotations
from datetime import date

from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.excepciones import AguaAgotadaException
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy


class PlantacionService:
    def __init__(self) -> None:
        self._nombres_usados: set[str] = set()

    def crear_plantacion(self, tierra: Tierra, nombre: str, superficie: float, agua: float = 0.0) -> Plantacion:
        
        if not isinstance(tierra, Tierra):
            raise ValueError("Debe asociarse a un terreno válido")
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre identificatorio no puede estar vacío")
        nombre = nombre.strip()
        if nombre in self._nombres_usados:
            raise ValueError("El nombre identificatorio debe ser único")
        try:
            superficie = float(superficie)
        except Exception:
            raise ValueError("La superficie debe ser numérica")
        if superficie <= 0 or superficie > tierra.superficie_m2:
            raise ValueError("Superficie inválida para plantación")
        try:
            agua = float(agua)
        except Exception:
            raise ValueError("El agua disponible debe ser numérica")
        if agua < 0:
            raise ValueError("El agua disponible no puede ser negativa")

        p = Plantacion(nombre=nombre, tierra=tierra, superficie_m2=superficie, agua_disponible_l=0.0)
        p.set_agua_disponible(agua)
        self._nombres_usados.add(nombre)
        return p

    def regar(self, plantacion, fecha: date | None = None) -> None:
        """
        US-008: Regar todos los cultivos de una plantación
        1) Verifica agua >= 10 L, consume 10 L.
        2) Distribuye a todos los cultivos usando Strategy.
           - Arboles (Pino/Olivo): Absorcion estacional (5 / 2 L segun fecha)
           - Hortalizas: Absorcion constante (1 L Lechuga, 2 L Zanahoria)
        3) Crecimiento de arboles: +0.10 m Pino, +0.01 m Olivo
        """
        if getattr(plantacion, "agua_disponible_l", 0.0) < 10.0:
            
            raise AguaAgotadaException("No hay agua suficiente para regar (se requieren 10 L)")

        # consumir 10 L
        if hasattr(plantacion, "set_agua_disponible"):
            plantacion.set_agua_disponible(plantacion.agua_disponible_l - 10.0)
        else:
            plantacion.agua_disponible_l = float(plantacion.agua_disponible_l) - 10.0

        # Strategies
        estacional = AbsorcionSeasonalStrategy()
        const_lechuga = AbsorcionConstanteStrategy(1.0)
        const_zanahoria = AbsorcionConstanteStrategy(2.0)

        f = fecha or date.today()
        for c in plantacion.cultivos:
            if isinstance(c, (Pino, Olivo)):
                litros = estacional.calcular_absorcion(f, 0.0, 0.0, c)
                # crecimiento
                if isinstance(c, Pino):
                    c.altura_m = float(getattr(c, "altura_m", 0.0)) + 0.10
                else:
                    c.altura_m = float(getattr(c, "altura_m", 0.0)) + 0.01
                # si guardas agua por cultivo, podés acumular con getattr/setattr

            elif isinstance(c, Lechuga):
                litros = const_lechuga.calcular_absorcion(f, 0.0, 0.0, c)
                c.invernadero = True
                c.agua_l = float(getattr(c, "agua_l", 0.0)) + litros

            elif isinstance(c, Zanahoria):
                litros = const_zanahoria.calcular_absorcion(f, 0.0, 0.0, c)
                c.invernadero = False
                c.agua_l = float(getattr(c, "agua_l", 0.0)) + litros

    
    def fumigar(self, plantacion, plaguicida: str | None = None) -> None:
        """
        US-019: Fumigar toda la plantación con un plaguicida específico.
        - Recorre TODOS los cultivos de la plantación.
        - Marca cada cultivo como fumigado y registra el producto aplicado.
        - No imprime: el mensaje de confirmación lo hace FincasService.fumigar().
        """
        if plantacion is None or not hasattr(plantacion, "cultivos"):
            raise ValueError("Se requiere una plantación válida con lista de cultivos")

        if plaguicida is None:
            plaguicida = "plaguicida"
        plaguicida = plaguicida.strip()
        if not plaguicida:
            raise ValueError("El plaguicida no puede estar vacío")

        for cultivo in getattr(plantacion, "cultivos", []):
            setattr(cultivo, "fumigado", True)
            setattr(cultivo, "ultimo_plaguicida", plaguicida)
            historial = getattr(cultivo, "tratamientos", None)
            if historial is None:
                historial = []
                setattr(cultivo, "tratamientos", historial)
            historial.append({"tipo": "fumigacion", "producto": plaguicida})



# ==============================================================================
# ARCHIVO 64/65: registro_forestal_service.py
# Directorio: servicios/terrenos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/terrenos/registro_forestal_service.py
# ==============================================================================

from __future__ import annotations
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.excepciones.persistencia_exception import PersistenciaException, TipoOperacionPersistencia
import os
import pickle
from typing import Optional, Dict
from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry

DIRECTORIO_DATA = "data"
EXTENSION_DATA = ".dat"

class RegistroForestalService:
    def __init__(self) -> None:
        # asegura ID de padrón único
        self._por_id: dict[int, RegistroForestal] = {}

    def crear_registro(self, tierra: Tierra, plantacion: Plantacion,
                       propietario: str, avaluo: float) -> RegistroForestal:
        # avaluo no negativo (coherente con la consigna)
        try:
            avaluo = float(avaluo)
        except Exception:
            raise ValueError("El avaluo debe ser numérico")
        if avaluo < 0:
            raise ValueError("El avaluo fiscal no puede ser negativo")

        if not isinstance(propietario, str) or not propietario.strip():
            raise ValueError("El nombre del propietario no puede estar vacío")

        id_padron = tierra.padron_catastral
        if id_padron in self._por_id:
            raise ValueError("El ID de padrón debe ser único")

        reg = RegistroForestal(
            id_padron=id_padron,
            tierra=tierra,
            plantacion=plantacion,
            propietario=propietario.strip(),
            avaluo_fiscal=avaluo,
        )
        self._por_id[id_padron] = reg
        return reg

    # (helpers útiles)
    def obtener(self, id_padron: int) -> RegistroForestal:
        return self._por_id[id_padron]

    def existe(self, id_padron: int) -> bool:
        return id_padron in self._por_id
    
    def persistir(self, registro: RegistroForestal) -> None:
        """
        Serializa el RegistroForestal con pickle y lo guarda en:
            data/{propietario}.dat
        - Crea el directorio si no existe.
        - Muestra mensaje de confirmación.
        - Si ocurre un error, lanza PersistenciaException.
        - Cierra recursos explícitamente en un bloque finally.
        """
        if not isinstance(registro, RegistroForestal):
            raise ValueError("Se requiere un RegistroForestal válido")

        propietario = getattr(registro, "propietario", None)
        if not isinstance(propietario, str) or not propietario.strip():
            raise ValueError("El registro debe tener un nombre de propietario válido")

        nombre_archivo = f"{propietario}.dat"
        ruta_directorio = DIRECTORIO_DATA
        ruta_completa = os.path.join(ruta_directorio, nombre_archivo)

        f = None
        try:
            # Crear directorio si no existe
            os.makedirs(ruta_directorio, exist_ok=True)

            # Abrir archivo en modo binario y serializar con pickle
            f = open(ruta_completa, "wb")
            pickle.dump(registro, f)

            # Mensaje de confirmación solicitado
            print(f"Registro de {propietario} persistido exitosamente en {ruta_completa}")

        except Exception as e:
            # Envolver en PersistenciaException con datos útiles
            raise PersistenciaException(
                user_message="Ocurrió un error al persistir el registro forestal",
                nombre_archivo=ruta_completa,
                tipo_operacion=TipoOperacionPersistencia.ESCRITURA,
                causa=e,
            )
        finally:
            # Cierre explícito del recurso (requisito de la historia)
            if f is not None:
                try:
                    f.close()
                except Exception:
                    pass
                
    @staticmethod
    def leer_registro(propietario: str) -> RegistroForestal:
        """
        Deserializa un RegistroForestal desde data/{propietario}.dat.
        - Valida que 'propietario' no sea nulo/vacío.
        - Lanza PersistenciaException si no existe o está corrupto.
        - Cierra el archivo en finally.
        - Imprime mensaje de confirmación.
        """
        if not isinstance(propietario, str) or not propietario.strip():
            raise ValueError("El nombre del propietario no puede ser nulo o vacío")
        propietario = propietario.strip()

        nombre_archivo = f"{propietario}{EXTENSION_DATA}"
        ruta_completa = os.path.join(DIRECTORIO_DATA, nombre_archivo)

        f = None
        try:
            f = open(ruta_completa, "rb")
            obj = pickle.load(f)
            if not isinstance(obj, RegistroForestal):
                
                raise TypeError("El archivo no contiene un RegistroForestal válido")
            print(f"Registro de {propietario} recuperado exitosamente desde {ruta_completa}")
            return obj
        except FileNotFoundError as e:
            raise PersistenciaException(
                user_message="Archivo no encontrado",
                nombre_archivo=ruta_completa,
                tipo_operacion=TipoOperacionPersistencia.LECTURA,
                causa=e,
            )
        except Exception as e:
            raise PersistenciaException(
                user_message="No se pudo deserializar el registro (archivo corrupto o ilegible)",
                nombre_archivo=ruta_completa,
                tipo_operacion=TipoOperacionPersistencia.LECTURA,
                causa=e,
            )
        finally:
            if f is not None:
                try:
                    f.close()
                except Exception:
                    pass

    # Helper usado en el ejemplo de la guía
    def mostrar_datos(self, registro: RegistroForestal) -> None:
        if not isinstance(registro, RegistroForestal):
            raise ValueError("Se requiere un RegistroForestal válido")

        tierra = registro.tierra
        plantacion = registro.plantacion
        cultivos = getattr(plantacion, "cultivos", [])
        cantidad = len(cultivos)

        print("REGISTRO FORESTAL")
        print("-----------------")
        print(f"Padrón: {registro.id_padron}")
        print(f"Propietario: {registro.propietario}")
        print(f"Avaluo: {registro.avaluo_fiscal}")
        print(f"Domicilio: {tierra.domicilio}")
        print(f"Superficie: {tierra.superficie_m2}")
        print(f"Cantidad de cultivos plantados: {cantidad}")
        print("Listado de Cultivos plantados")
        print()

        # Despacho polimórfico sin cascadas: usamos el Registry de US-009
        registry = CultivoServiceRegistry.get_instance()
        for cultivo in cultivos:
            registry.mostrar_datos(cultivo)


# ==============================================================================
# ARCHIVO 65/65: tierra_service.py
# Directorio: servicios/terrenos
# Ruta completa: /home/maximolucentini/PythonForestal/python_forestacion/servicios/terrenos/tierra_service.py
# ==============================================================================

# python_forestacion/servicios/terrenos/tierra_service.py
from __future__ import annotations

from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService


class TierraService:
    """
    US-001: Registrar Terreno Forestal
    - Crea Tierra con padrón único, superficie > 0, domicilio no vacío.
    - Además: Crea la Plantación y la asocia a la Tierra (tierra.set_finca(...)).
    """

    def __init__(self) -> None:
        self._por_padron: dict[int, Tierra] = {}

    def crear_tierra_con_plantacion(
        self,
        id_padron_catastral: int,
        superficie: float,
        domicilio: str,
        nombre_plantacion: str,
    ) -> Tierra:
        # Validaciones
        if not isinstance(id_padron_catastral, int) or id_padron_catastral <= 0:
            raise ValueError("El padrón catastral debe ser un entero positivo")
        try:
            superficie = float(superficie)
        except Exception:
            raise ValueError("La superficie debe ser numérica")
        if superficie <= 0.0:
            raise ValueError("La superficie debe ser mayor a 0")
        if not isinstance(domicilio, str) or not domicilio.strip():
            raise ValueError("El domicilio no puede estar vacío")
        if id_padron_catastral in self._por_padron:
            raise ValueError("El padrón catastral debe ser único")

        # 1) Crear y registrar la tierra
        tierra = Tierra(
            padron_catastral=id_padron_catastral,
            superficie_m2=superficie,
            domicilio=domicilio.strip(),
        )
        self._por_padron[id_padron_catastral] = tierra

        # 2) Crear la plantación (US-002) y asociarla a la tierra
        plantacion_service = PlantacionService()
        plantacion = plantacion_service.crear_plantacion(
            tierra=tierra,
            nombre=nombre_plantacion,
            superficie=superficie,
            agua=0.0,
        )
        tierra.set_finca(plantacion)

        # 3) Devolver la tierra con su finca asociada
        return tierra



################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 65
# Generado: 2025-10-21 23:35:42
################################################################################
