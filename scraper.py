# scraper.py
# ============================================================
# CAPA DE COMUNICACIÓN CON GOOGLE FLIGHTS
# ============================================================
# Responsabilidades:
# 1. Construir URLs y payloads
# 2. Codificar requests
# 3. Ejecutar peticiones HTTP
# 4. Extraer precio mínimo de respuestas
# ============================================================

import json
import time
import base64
from urllib.parse import quote
import requests

# Importar configuración (solo datos, no lógica de negocio)
from config import KG_CITIES, GOOGLE_FLIGHTS_PARAMS, REQUEST_TIMEOUT

# Importar funciones de parsing (NO se modifican)
from analizar import decode_text, extract_flights_from_text


# ============================================================
# 1. CONSTRUCTOR DE URL DIRECTA (para compartir resultados)
# ============================================================
def build_google_flights_url(origin_iata: str, dest_iata: str, date_out: str, date_back: str) -> str:
    """
    Construye la URL de Google Flights para los parámetros dados.
    
    Args:
        origin_iata: Código IATA origen (ej: "BOG")
        dest_iata: Código IATA destino (ej: "SMR")
        date_out: Fecha salida (YYYY-MM-DD)
        date_back: Fecha regreso (YYYY-MM-DD)
    
    Returns:
        URL completa para compartir
    """
    # Plantilla con placeholders ÚNICOS que no aparecen en otro lugar
    template_tfs = "CBwQAhoqEgoy{OUT}ag0IAhIJL20vMDFkenljcg0IAxIJL20vMDJuc2xjGioSCj{BACK}DQgDEgkvbS8wMm5zbGNyDQgCEgkvbS8wMWR6eWNAAUgBcAGCAQsI____________AZgBAQ"
    
    def encode_out(date_str: str) -> str:
        """Codifica fecha de salida para URL"""
        return base64.b64encode(f"{date_str[1:4]}-{date_str[5:]}".encode()).decode().rstrip('=')
    
    def encode_back(date_str: str) -> str:
        """Codifica fecha de regreso para URL (con manejo de días especiales)"""
        day = date_str[8:10]
        day_encoded = base64.b64encode(day.encode()).decode().rstrip('=')
        # Días especiales: 08 -> "MDg", 09 -> "MDl"
        if day == "08":
            day_fixed = "MDg"
        elif day == "09":
            day_fixed = "MDl"
        else:
            day_fixed = day_encoded
        return f"IwMjYtMDYt{day_fixed}q"
    
    date_out_enc = encode_out(date_out)
    date_back_enc = encode_back(date_back)
    
    # Reemplazar placeholders
    tfs = template_tfs.replace("{OUT}", date_out_enc).replace("{BACK}", date_back_enc)
    
    return f"https://www.google.com/travel/flights/search?tfs={tfs}"


# ============================================================
# 2. CONSTRUCTOR DEL PAYLOAD INTERNO
# ============================================================
def build_payload(origin_iata: str, dest_iata: str, date_out: str, date_back: str, trip_type: int = 2) -> list:
    """
    Construye el payload que Google Flights espera en la request.
    
    Args:
        origin_iata: Código IATA origen
        dest_iata: Código IATA destino
        date_out: Fecha salida (YYYY-MM-DD)
        date_back: Fecha regreso (YYYY-MM-DD)
        trip_type: 1 = solo ida, 2 = ida y vuelta
    
    Returns:
        Lista con la estructura del payload
    """
    origin_kg, origin_type = KG_CITIES[origin_iata]
    dest_kg, dest_type = KG_CITIES[dest_iata]
    
    outbound_trip = [
        [[[origin_kg, origin_type]]],
        [[[dest_kg, dest_type]]],
        None, 0, None, None,
        date_out,
        None, None, None, None, None, None, None, 3
    ]
    
    trips = [outbound_trip]
    
    if trip_type == 2:
        return_trip = [
            [[[dest_kg, dest_type]]],
            [[[origin_kg, origin_type]]],
            None, 0, None, None,
            date_back,
            None, None, None, None, None, None, None, 3
        ]
        trips.append(return_trip)
    
    payload = [
        [],
        [
            None, None, 1, None, [], 1, [1, 0, 0, 0],
            None, None, None, None, None, None,
            trips,
            None, None, None, 1
        ],
        0, 0, 0, trip_type
    ]
    
    return payload


# ============================================================
# 3. CODIFICACIÓN DEL PAYLOAD
# ============================================================
def encode_f_req(payload: list) -> str:
    """
    Codifica el payload en el formato que Google Flights espera.
    
    Args:
        payload: Lista con la estructura del payload
    
    Returns:
        String codificado para enviar como 'f.req'
    """
    main_json = json.dumps(payload, separators=(',', ':'), ensure_ascii=False)
    wrapper = [None, main_json]
    wrapper_json = json.dumps(wrapper, separators=(',', ':'), ensure_ascii=False)
    encoded = quote(wrapper_json, safe='')
    return encoded


# ============================================================
# 4. EJECUCIÓN DE CONSULTA A GOOGLE FLIGHTS
# ============================================================
def search_flights(origin: str, destination: str, date_out: str, date_back: str,
                   cookies: dict, headers: dict, at_token: str) -> str:
    """
    Realiza la petición POST a Google Flights y retorna la respuesta cruda.
    
    Args:
        origin: Código IATA origen
        destination: Código IATA destino
        date_out: Fecha salida (YYYY-MM-DD)
        date_back: Fecha regreso (YYYY-MM-DD)
        cookies: Diccionario de cookies de sesión
        headers: Diccionario de headers HTTP
        at_token: Token de autenticación
    
    Returns:
        Texto de respuesta crudo (sin decodificar)
    """
    payload_obj = build_payload(origin, destination, date_out, date_back, trip_type=2)
    freq_value = encode_f_req(payload_obj)
    
    full_data = f"f.req={freq_value}&at={at_token}&"
    
    # Usar parámetros desde config.py
    params = GOOGLE_FLIGHTS_PARAMS.copy()
    params['_reqid'] = str(int(time.time() * 1000) % 10000000)
    
    response = requests.post(
        'https://www.google.com/_/FlightsFrontendUi/data/travel.frontend.flights.FlightsFrontendService/GetShoppingResults',
        params=params,
        cookies=cookies,
        headers=headers,
        data=full_data,
        timeout=REQUEST_TIMEOUT
    )
    
    return response.text


# ============================================================
# 5. EXTRACCIÓN DEL PRECIO MÍNIMO
# ============================================================
def get_min_price(response_text: str) -> int | None:
    """
    Extrae el precio mínimo de la respuesta de Google Flights.
    
    Args:
        response_text: Texto de respuesta crudo (sin decodificar)
    
    Returns:
        Precio mínimo en COP, o None si no se encontraron precios
    """
    try:
        decoded = decode_text(response_text)
        flights = extract_flights_from_text(decoded)
        prices = [f.get('price_cop', 0) for f in flights if f.get('price_cop', 0) > 0]
        if prices:
            return min(prices)
        return None
    except Exception as e:
        # Nota: En producción, esto debería usar logging, no print
        print(f"   ⚠️ Error extrayendo precios: {e}")
        return None