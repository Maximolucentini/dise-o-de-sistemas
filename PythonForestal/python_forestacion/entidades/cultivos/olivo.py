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

