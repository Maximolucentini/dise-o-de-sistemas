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
