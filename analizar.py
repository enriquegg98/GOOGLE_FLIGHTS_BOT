# extract_flights_final.py
import re
import json
import csv

def decode_text(text: str) -> str:
    """Decodifica secuencias de escape"""
    replacements = [
        ('\\u003d', '='),
        ('\\u0022', '"'),
        ('\\"', '"'),
        ('\\\\', '\\'),
        ('\\/', '/'),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    return text

def extract_flights_from_text(decoded_text: str) -> list:
    """
    Extrae vuelos en el MISMO ORDEN que aparecen en la UI
    """
    flights = []
    
    # Buscar todas las ocurrencias de vuelos en el orden que aparecen
    pattern_flight = r'\[\"([A-Z0-9]{2})\",\s*\[\"([^\"]+)\"\],\s*\[(.*?)\],\s*\"([A-Z]{3})\",\s*\[(\d{4},\d{1,2},\d{1,2})\],\s*\[(\d{1,2}(?:,\d{1,2})?)\],\s*\"([A-Z]{3})\",\s*\[(\d{4},\d{1,2},\d{1,2})\],\s*\[(\d{1,2}(?:,\d{1,2})?)\],\s*(\d+)'
    
    matches = re.findall(pattern_flight, decoded_text, re.DOTALL)
    
    # Extraer todos los precios en orden
    price_pattern = r'\[\s*null\s*,\s*(\d{5,7})\s*\]'
    all_prices = re.findall(price_pattern, decoded_text)
    
    for idx, match in enumerate(matches):
        airline_code = match[0]
        airline_name = match[1]
        segment_data = match[2]
        origin = match[3]
        origin_date = match[4].replace(',', '-')
        origin_time_raw = match[5]
        destination = match[6]
        destination_date = match[7].replace(',', '-')
        destination_time_raw = match[8]
        duration = int(match[9])
        
        # Limpiar tiempos
        if ',' in origin_time_raw:
            h, m = origin_time_raw.split(',')
            origin_time = f"{int(h):02d}:{int(m):02d}"
        else:
            origin_time = f"{int(origin_time_raw):02d}:00"
        
        if ',' in destination_time_raw:
            h, m = destination_time_raw.split(',')
            destination_time = f"{int(h):02d}:{int(m):02d}"
        else:
            destination_time = f"{int(destination_time_raw):02d}:00"
        
        # Extraer número de vuelo
        flight_number = ''
        flight_num_pattern = r'\[\"([A-Z0-9]{2})\",\s*\"([A-Z0-9]+)\"'
        flight_num_match = re.search(flight_num_pattern, segment_data)
        if flight_num_match:
            flight_number = flight_num_match.group(2)
        
        # Asignar precio en orden
        price = 0
        if idx < len(all_prices):
            price = int(all_prices[idx])
        
        # Determinar si es vuelo directo o con conexión
        airports = re.findall(r'\"([A-Z]{3})\"', segment_data)
        has_connection = len(airports) > 2
        
        # Convertir hora a minutos para posible ordenamiento (opcional)
        hour, minute = map(int, origin_time.split(':'))
        time_minutes = hour * 60 + minute
        
        flight = {
            'order': idx + 1,  # Posición en la UI
            'type': 'direct' if not has_connection else 'connecting',
            'airline_code': airline_code,
            'airline_name': airline_name,
            'flight_number': flight_number,
            'origin': origin,
            'origin_date': origin_date,
            'origin_time': origin_time,
            'origin_time_minutes': time_minutes,
            'destination': destination,
            'destination_date': destination_date,
            'destination_time': destination_time,
            'duration_minutes': duration,
            'price_cop': price,
            'has_connection': has_connection
        }
        
        # Si tiene conexión, agregar información adicional
        if has_connection and len(airports) >= 3:
            flight['route'] = f"{airports[0]} → {airports[1]} → {airports[-1]}"
            flight['connection_city'] = airports[1]
        
        flights.append(flight)
    
    return flights

def main():
    print("=" * 80)
    print("EXTRACTOR DE VUELOS - ORDEN ORIGINAL DE LA UI")
    print("=" * 80)
    
    # Leer archivo completo
    try:
        with open('google_resp.txt', 'r', encoding='utf-8') as f:
            raw_data = f.read()
    except FileNotFoundError:
        print("❌ Error: No se encuentra el archivo 'google_resp.txt'")
        return
    
    print(f"✅ Archivo cargado: {len(raw_data)} caracteres")
    
    # Decodificar
    decoded = decode_text(raw_data)
    print("✅ Texto decodificado")
    
    # Extraer vuelos (en orden de aparición)
    print("\n🔍 Extrayendo vuelos en orden de UI...")
    all_flights = extract_flights_from_text(decoded)
    print(f"   Encontrados: {len(all_flights)} vuelos")
    
    # Eliminar duplicados preservando orden
    unique_flights = []
    seen_keys = set()
    
    for flight in all_flights:
        key = (flight['airline_code'], flight['origin'], flight['destination'], 
               flight['origin_time'], flight['flight_number'])
        
        if key not in seen_keys:
            seen_keys.add(key)
            unique_flights.append(flight)
    
    print(f"   Después de eliminar duplicados: {len(unique_flights)} vuelos")
    
    # Filtrar vuelos inválidos
    valid_flights = [f for f in unique_flights if f['origin'] != f['destination']]
    
    print("\n" + "=" * 80)
    print("VUELOS EN EL MISMO ORDEN QUE LA UI")
    print("=" * 80)
    
    print(f"\n✈️  TOTAL VUELOS: {len(valid_flights)}")
    
    # Mostrar vuelos en el orden de la UI (sin reordenar)
    print("\n📋 LISTA COMPLETA (orden UI):")
    print("-" * 80)
    
    for flight in valid_flights:
        price = flight.get('price_cop', 0)
        price_str = f"${price:,.0f} COP" if price > 0 else "Precio no disponible"
        print(f"{flight['order']:2}. {flight['origin_time']} → {flight['destination_time']} | "
              f"{flight['airline_code']} {flight['flight_number']} | {price_str}")
    
    # Estadísticas por aerolínea
    print("\n📊 ESTADÍSTICAS POR AEROLÍNEA:")
    print("-" * 80)
    
    airline_flights = {}
    for f in valid_flights:
        code = f['airline_code']
        if code not in airline_flights:
            airline_flights[code] = []
        airline_flights[code].append(f)
    
    for code in sorted(airline_flights.keys()):
        flights_list = airline_flights[code]
        name = flights_list[0]['airline_name']
        prices = [f.get('price_cop', 0) for f in flights_list if f.get('price_cop', 0) > 0]
        
        print(f"\n   {code} ({name}): {len(flights_list)} vuelos")
        if prices:
            min_price = min(prices)
            max_price = max(prices)
            avg_price = sum(prices) // len(prices)
            print(f"      💰 Precios: Mínimo ${min_price:,.0f} | Máximo ${max_price:,.0f} | Promedio ${avg_price:,.0f} COP")
    
    # Guardar a CSV (preservando orden)
    with open('vuelos_completos_final.csv', 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['order', 'type', 'airline_code', 'airline_name', 'flight_number', 
                     'origin', 'origin_time', 'origin_date', 'destination', 
                     'destination_time', 'destination_date', 'duration_minutes', 
                     'price_cop', 'has_connection', 'route', 'connection_city']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for flight in valid_flights:
            row = {k: flight.get(k, '') for k in fieldnames}
            writer.writerow(row)
    
    print(f"\n✅ CSV guardado: vuelos_completos_final.csv")
    
    # Guardar JSON (preservando orden)
    with open('vuelos_completos_final.json', 'w', encoding='utf-8') as f:
        json.dump(valid_flights, f, indent=2, ensure_ascii=False)
    
    print(f"✅ JSON guardado: vuelos_completos_final.json")

if __name__ == "__main__":
    main()