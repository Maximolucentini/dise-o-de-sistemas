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
