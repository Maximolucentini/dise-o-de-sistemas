from .forestacion_exception import ForestacionException

class SuperficieInsuficienteException(ForestacionException):
    def __init__(self, superficie_plantacion: float, superficie_tierra: float):
        msg = (f"La superficie de la plantación ({superficie_plantacion} m²) "
               f"excede la superficie de la tierra ({superficie_tierra} m²).")
        super().__init__(msg)
        self.superficie_plantacion = float(superficie_plantacion)
        self.superficie_tierra = float(superficie_tierra)
