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
