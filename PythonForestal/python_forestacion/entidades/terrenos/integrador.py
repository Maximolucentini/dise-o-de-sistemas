"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/entidades/terrenos
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/terrenos/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: plantacion.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/terrenos/plantacion.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 3/4: registro_forestal.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/terrenos/registro_forestal.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 4/4: tierra.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/entidades/terrenos/tierra.py
# ================================================================================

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


