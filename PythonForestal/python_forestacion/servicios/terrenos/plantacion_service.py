from __future__ import annotations
from datetime import date

from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.excepciones import AguaAgotadaException
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy


class PlantacionService:
    def __init__(self) -> None:
        self._nombres_usados: set[str] = set()

    def crear_plantacion(self, tierra: Tierra, nombre: str, superficie: float, agua: float = 0.0) -> Plantacion:
        
        if not isinstance(tierra, Tierra):
            raise ValueError("Debe asociarse a un terreno válido")
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre identificatorio no puede estar vacío")
        nombre = nombre.strip()
        if nombre in self._nombres_usados:
            raise ValueError("El nombre identificatorio debe ser único")
        try:
            superficie = float(superficie)
        except Exception:
            raise ValueError("La superficie debe ser numérica")
        if superficie <= 0 or superficie > tierra.superficie_m2:
            raise ValueError("Superficie inválida para plantación")
        try:
            agua = float(agua)
        except Exception:
            raise ValueError("El agua disponible debe ser numérica")
        if agua < 0:
            raise ValueError("El agua disponible no puede ser negativa")

        p = Plantacion(nombre=nombre, tierra=tierra, superficie_m2=superficie, agua_disponible_l=0.0)
        p.set_agua_disponible(agua)
        self._nombres_usados.add(nombre)
        return p

    def regar(self, plantacion, fecha: date | None = None) -> None:
        """
        US-008: Regar todos los cultivos de una plantación
        1) Verifica agua >= 10 L, consume 10 L.
        2) Distribuye a todos los cultivos usando Strategy.
           - Arboles (Pino/Olivo): Absorcion estacional (5 / 2 L segun fecha)
           - Hortalizas: Absorcion constante (1 L Lechuga, 2 L Zanahoria)
        3) Crecimiento de arboles: +0.10 m Pino, +0.01 m Olivo
        """
        if getattr(plantacion, "agua_disponible_l", 0.0) < 10.0:
            
            raise AguaAgotadaException("No hay agua suficiente para regar (se requieren 10 L)")

        # consumir 10 L
        if hasattr(plantacion, "set_agua_disponible"):
            plantacion.set_agua_disponible(plantacion.agua_disponible_l - 10.0)
        else:
            plantacion.agua_disponible_l = float(plantacion.agua_disponible_l) - 10.0

        # Strategies
        estacional = AbsorcionSeasonalStrategy()
        const_lechuga = AbsorcionConstanteStrategy(1.0)
        const_zanahoria = AbsorcionConstanteStrategy(2.0)

        f = fecha or date.today()
        for c in plantacion.cultivos:
            if isinstance(c, (Pino, Olivo)):
                litros = estacional.calcular_absorcion(f, 0.0, 0.0, c)
                # crecimiento
                if isinstance(c, Pino):
                    c.altura_m = float(getattr(c, "altura_m", 0.0)) + 0.10
                else:
                    c.altura_m = float(getattr(c, "altura_m", 0.0)) + 0.01
                # si guardas agua por cultivo, podés acumular con getattr/setattr

            elif isinstance(c, Lechuga):
                litros = const_lechuga.calcular_absorcion(f, 0.0, 0.0, c)
                c.invernadero = True
                c.agua_l = float(getattr(c, "agua_l", 0.0)) + litros

            elif isinstance(c, Zanahoria):
                litros = const_zanahoria.calcular_absorcion(f, 0.0, 0.0, c)
                c.invernadero = False
                c.agua_l = float(getattr(c, "agua_l", 0.0)) + litros

    
    def fumigar(self, plantacion, plaguicida: str | None = None) -> None:
        """
        US-019: Fumigar toda la plantación con un plaguicida específico.
        - Recorre TODOS los cultivos de la plantación.
        - Marca cada cultivo como fumigado y registra el producto aplicado.
        - No imprime: el mensaje de confirmación lo hace FincasService.fumigar().
        """
        if plantacion is None or not hasattr(plantacion, "cultivos"):
            raise ValueError("Se requiere una plantación válida con lista de cultivos")

        if plaguicida is None:
            plaguicida = "plaguicida"
        plaguicida = plaguicida.strip()
        if not plaguicida:
            raise ValueError("El plaguicida no puede estar vacío")

        for cultivo in getattr(plantacion, "cultivos", []):
            setattr(cultivo, "fumigado", True)
            setattr(cultivo, "ultimo_plaguicida", plaguicida)
            historial = getattr(cultivo, "tratamientos", None)
            if historial is None:
                historial = []
                setattr(cultivo, "tratamientos", historial)
            historial.append({"tipo": "fumigacion", "producto": plaguicida})

