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