"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/servicios/personal
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/personal/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: trabajador_service.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/personal/trabajador_service.py
# ================================================================================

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



