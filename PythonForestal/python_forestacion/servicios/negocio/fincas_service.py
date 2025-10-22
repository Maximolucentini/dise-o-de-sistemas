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