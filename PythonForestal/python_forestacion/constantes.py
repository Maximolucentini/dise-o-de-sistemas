# Constantes generales del sistema

# US-013: timeout para esperar la finalización de hilos (segundos)
THREAD_JOIN_TIMEOUT = 2.0
SUP_M2_PINO = 2.0
SUP_M2_OLIVO = 3.0
SUP_M2_LECHUGA = 0.10
SUP_M2_ZANAHORIA = 0.15
TEMP_MIN_RIEGO = 8      # °C
TEMP_MAX_RIEGO = 15     # °C
HUMEDAD_MAX_RIEGO = 50  # %
INTERVALO_CONTROL_RIEGO = 2.5 
INTERVALO_SENSOR_HUMEDAD = 3.0  # segundos (configurable)
SENSOR_HUMEDAD_MIN = 0          # %
SENSOR_HUMEDAD_MAX = 100       # %
INTERVALO_SENSOR_TEMPERATURA = 2.0  # segundos (configurable)
SENSOR_TEMP_MIN = -25               # °C
SENSOR_TEMP_MAX = 50                # °C
# Estaciones (ejemplo del enunciado: mar-ago = verano; sep-feb = invierno)
MES_INICIO_VERANO = 3   # marzo
MES_FIN_VERANO    = 8   # agosto

# Litros por riego
ABSORCION_SEASONAL_VERANO  = 5  # L
ABSORCION_SEASONAL_INVIERNO = 2 # L

# (opcional por defecto para hortalizas)
ABSORCION_CONSTANTE_HORTALIZA = 2
SUPERFICIE_PINO = 2.0        # m² por pino
AGUA_INICIAL_PINO = 2.0      # litros (se reserva para el pino)
ALTURA_INICIAL_ARBOL = 1.0   # metros
SUPERFICIE_OLIVO = 3.0        # m² por olivo
AGUA_INICIAL_OLIVO = 5.0      # litros
ALTURA_INICIAL_OLIVO = 0.5    # metros (más bajo que pino)
SUPERFICIE_LECHUGA = 0.10   # m² por planta
AGUA_INICIAL_LECHUGA = 1.0  # litros
SUPERFICIE_ZANAHORIA = 0.15   # m² por planta
AGUA_INICIAL_ZANAHORIA = 0.0  # litros (sin agua inicial)