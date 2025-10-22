"""
Archivo integrador generado automaticamente
Directorio: /home/maximolucentini/PythonForestal/python_forestacion/servicios/terrenos
Fecha: 2025-10-21 23:35:42
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/terrenos/__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: plantacion_service.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/terrenos/plantacion_service.py
# ================================================================================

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



# ================================================================================
# ARCHIVO 3/4: registro_forestal_service.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/terrenos/registro_forestal_service.py
# ================================================================================

from __future__ import annotations
from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.entidades.terrenos.tierra import Tierra
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.excepciones.persistencia_exception import PersistenciaException, TipoOperacionPersistencia
import os
import pickle
from typing import Optional, Dict
from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry

DIRECTORIO_DATA = "data"
EXTENSION_DATA = ".dat"

class RegistroForestalService:
    def __init__(self) -> None:
        # asegura ID de padrón único
        self._por_id: dict[int, RegistroForestal] = {}

    def crear_registro(self, tierra: Tierra, plantacion: Plantacion,
                       propietario: str, avaluo: float) -> RegistroForestal:
        # avaluo no negativo (coherente con la consigna)
        try:
            avaluo = float(avaluo)
        except Exception:
            raise ValueError("El avaluo debe ser numérico")
        if avaluo < 0:
            raise ValueError("El avaluo fiscal no puede ser negativo")

        if not isinstance(propietario, str) or not propietario.strip():
            raise ValueError("El nombre del propietario no puede estar vacío")

        id_padron = tierra.padron_catastral
        if id_padron in self._por_id:
            raise ValueError("El ID de padrón debe ser único")

        reg = RegistroForestal(
            id_padron=id_padron,
            tierra=tierra,
            plantacion=plantacion,
            propietario=propietario.strip(),
            avaluo_fiscal=avaluo,
        )
        self._por_id[id_padron] = reg
        return reg

    # (helpers útiles)
    def obtener(self, id_padron: int) -> RegistroForestal:
        return self._por_id[id_padron]

    def existe(self, id_padron: int) -> bool:
        return id_padron in self._por_id
    
    def persistir(self, registro: RegistroForestal) -> None:
        """
        Serializa el RegistroForestal con pickle y lo guarda en:
            data/{propietario}.dat
        - Crea el directorio si no existe.
        - Muestra mensaje de confirmación.
        - Si ocurre un error, lanza PersistenciaException.
        - Cierra recursos explícitamente en un bloque finally.
        """
        if not isinstance(registro, RegistroForestal):
            raise ValueError("Se requiere un RegistroForestal válido")

        propietario = getattr(registro, "propietario", None)
        if not isinstance(propietario, str) or not propietario.strip():
            raise ValueError("El registro debe tener un nombre de propietario válido")

        nombre_archivo = f"{propietario}.dat"
        ruta_directorio = DIRECTORIO_DATA
        ruta_completa = os.path.join(ruta_directorio, nombre_archivo)

        f = None
        try:
            # Crear directorio si no existe
            os.makedirs(ruta_directorio, exist_ok=True)

            # Abrir archivo en modo binario y serializar con pickle
            f = open(ruta_completa, "wb")
            pickle.dump(registro, f)

            # Mensaje de confirmación solicitado
            print(f"Registro de {propietario} persistido exitosamente en {ruta_completa}")

        except Exception as e:
            # Envolver en PersistenciaException con datos útiles
            raise PersistenciaException(
                user_message="Ocurrió un error al persistir el registro forestal",
                nombre_archivo=ruta_completa,
                tipo_operacion=TipoOperacionPersistencia.ESCRITURA,
                causa=e,
            )
        finally:
            # Cierre explícito del recurso (requisito de la historia)
            if f is not None:
                try:
                    f.close()
                except Exception:
                    pass
                
    @staticmethod
    def leer_registro(propietario: str) -> RegistroForestal:
        """
        Deserializa un RegistroForestal desde data/{propietario}.dat.
        - Valida que 'propietario' no sea nulo/vacío.
        - Lanza PersistenciaException si no existe o está corrupto.
        - Cierra el archivo en finally.
        - Imprime mensaje de confirmación.
        """
        if not isinstance(propietario, str) or not propietario.strip():
            raise ValueError("El nombre del propietario no puede ser nulo o vacío")
        propietario = propietario.strip()

        nombre_archivo = f"{propietario}{EXTENSION_DATA}"
        ruta_completa = os.path.join(DIRECTORIO_DATA, nombre_archivo)

        f = None
        try:
            f = open(ruta_completa, "rb")
            obj = pickle.load(f)
            if not isinstance(obj, RegistroForestal):
                
                raise TypeError("El archivo no contiene un RegistroForestal válido")
            print(f"Registro de {propietario} recuperado exitosamente desde {ruta_completa}")
            return obj
        except FileNotFoundError as e:
            raise PersistenciaException(
                user_message="Archivo no encontrado",
                nombre_archivo=ruta_completa,
                tipo_operacion=TipoOperacionPersistencia.LECTURA,
                causa=e,
            )
        except Exception as e:
            raise PersistenciaException(
                user_message="No se pudo deserializar el registro (archivo corrupto o ilegible)",
                nombre_archivo=ruta_completa,
                tipo_operacion=TipoOperacionPersistencia.LECTURA,
                causa=e,
            )
        finally:
            if f is not None:
                try:
                    f.close()
                except Exception:
                    pass

    # Helper usado en el ejemplo de la guía
    def mostrar_datos(self, registro: RegistroForestal) -> None:
        if not isinstance(registro, RegistroForestal):
            raise ValueError("Se requiere un RegistroForestal válido")

        tierra = registro.tierra
        plantacion = registro.plantacion
        cultivos = getattr(plantacion, "cultivos", [])
        cantidad = len(cultivos)

        print("REGISTRO FORESTAL")
        print("-----------------")
        print(f"Padrón: {registro.id_padron}")
        print(f"Propietario: {registro.propietario}")
        print(f"Avaluo: {registro.avaluo_fiscal}")
        print(f"Domicilio: {tierra.domicilio}")
        print(f"Superficie: {tierra.superficie_m2}")
        print(f"Cantidad de cultivos plantados: {cantidad}")
        print("Listado de Cultivos plantados")
        print()

        # Despacho polimórfico sin cascadas: usamos el Registry de US-009
        registry = CultivoServiceRegistry.get_instance()
        for cultivo in cultivos:
            registry.mostrar_datos(cultivo)


# ================================================================================
# ARCHIVO 4/4: tierra_service.py
# Ruta: /home/maximolucentini/PythonForestal/python_forestacion/servicios/terrenos/tierra_service.py
# ================================================================================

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


