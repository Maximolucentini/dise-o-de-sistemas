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
