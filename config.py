# config.py
# ============================================================
# CONFIGURACIÓN CENTRALIZADA
# ============================================================
import os
from pathlib import Path

# ============================================================
# 1. DIRECTORIOS BASE
# ============================================================
# Obtener el directorio raíz del proyecto (donde está este archivo)
BASE_DIR = Path(__file__).parent.absolute()

# Subdirectorios
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

# ============================================================
# 2. RUTAS DE ARCHIVOS
# ============================================================
def get_data_path(filename: str) -> Path:
    """Retorna ruta absoluta dentro de data/"""
    DATA_DIR.mkdir(exist_ok=True)  # Crear si no existe
    return DATA_DIR / filename

def get_logs_path(filename: str) -> Path:
    """Retorna ruta absoluta dentro de logs/"""
    LOGS_DIR.mkdir(exist_ok=True)  # Crear si no existe
    return LOGS_DIR / filename

# Archivos específicos (por ahora se usan en el directorio raíz,
# pero los dejamos configurados para cuando migremos main.py)
HISTORICO_CSV = get_data_path("historico.csv")
NOTIFICACIONES_JSON = get_data_path("notificaciones.json")
RESULTADOS_JSON = get_data_path("resultados_precios.json")  # Temporal
RESULTADOS_CSV = get_data_path("resultados_precios.csv")    # Temporal
LOG_FILE = get_logs_path("bot.log")

# ============================================================
# 3. MAPA DE CIUDADES (IATA → Knowledge Graph ID)
# ============================================================
KG_CITIES = {
    "BOG": ["/m/01dzyc", 4],   # Bogotá
    "SMR": ["/m/02nslc", 5],   # Santa Marta
    "BAQ": ["/m/02b84b", 4],   # Barranquilla
    "CLO": ["/m/01pssf", 4],   # Cali
    "CTG": ["/m/0h45n", 4],    # Cartagena
    "MDE": ["/m/01x_6s", 4],   # Medellín
    "PEI": ["/m/05j_kd", 4],   # Pereira
    "VUP": ["/m/0315bq", 4],   # Valledupar
}

# ============================================================
# 4. CONFIGURACIÓN DE BÚSQUEDA
# ============================================================
SEARCH_CONFIG = {
    "origin": "BOG",           # Código IATA origen
    "destination": "SMR",      # Código IATA destino
    "start_date": "2026-06-01", # Fecha inicio búsqueda (YYYY-MM-DD)
    "end_date": "2026-06-30",   # Fecha fin búsqueda (YYYY-MM-DD)
    "stay_days": 7,             # Duración estadía en días
    "max_requests_per_minute": 5, # Rate limiting (consultas por minuto)
}

# ============================================================
# 5. CONFIGURACIÓN DE SALIDA (prints/logs)
# ============================================================
# Nivel de detalle en consola (True = mostrar todo, False = solo resultados)
VERBOSE = True

# Si True, guarda resultados intermedios en data/
SAVE_INTERMEDIATE_RESULTS = True

# ============================================================
# 6. PARÁMETROS TÉCNICOS (NO CAMBIAR A MENOS QUE SEA NECESARIO)
# ============================================================
# Parámetros fijos de la API de Google Flights
GOOGLE_FLIGHTS_PARAMS = {
    "f.sid": "-5434336744410296598",
    "bl": "boq_travel-frontend-flights-ui_20260422.00_p2",
    "hl": "es",
    "soc-app": "162",
    "soc-platform": "1",
    "soc-device": "1",
    "rt": "c",
}

# Timeout para requests (segundos)
REQUEST_TIMEOUT = 30



# ============================================================
# TELEGRAM CONFIGURACIÓN
# ============================================================
# Horario de ejecución automática (formato 24h)
SCHEDULE_HOUR = 8   # 8:00 AM
SCHEDULE_MINUTE = 0

# Umbral para notificar bajadas de precio (%)
PRICE_DROP_THRESHOLD_PERCENT = 10  # Notificar si baja 10% o más