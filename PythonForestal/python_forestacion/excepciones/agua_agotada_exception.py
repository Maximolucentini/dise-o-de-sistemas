from .forestacion_exception import ForestacionException

class AguaAgotadaException(ForestacionException):
    def __init__(self, requerido: float, disponible: float):
        super().__init__(
            f"Agua insuficiente: requiere {requerido:.2f} L y hay {disponible:.2f} L."
        )
        self.requerido = float(requerido)
        self.disponible = float(disponible)
