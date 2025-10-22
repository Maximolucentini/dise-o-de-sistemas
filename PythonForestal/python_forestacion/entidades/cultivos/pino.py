from __future__ import annotations
from dataclasses import dataclass
from python_forestacion.entidades.cultivos.arbol import Arbol

@dataclass
class Pino(Arbol):
    nombre: str = "Pino"
    # altura_m hereda de Arbol (default 0.0)
