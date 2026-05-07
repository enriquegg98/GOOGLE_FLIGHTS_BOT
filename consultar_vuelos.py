# consultar_vuelos.py (VERSIÓN MÓDULO - SIN EJECUCIÓN DIRECTA)
import json
import time
import random
import csv
from datetime import datetime, timedelta

from config import SEARCH_CONFIG, RESULTADOS_JSON, RESULTADOS_CSV
from scraper import search_flights, get_min_price, build_google_flights_url


def find_cheapest_dates(origin, destination, start_date, end_date, 
                        cookies, headers, at_token,
                        stay_days=7, max_requests_per_minute=10):
    """(Misma función que antes - sin cambios)"""
    current = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")
    
    best_price = float('inf')
    best_dates = None
    best_url = None
    results = []
    
    request_interval = 60.0 / max_requests_per_minute
    
    print(f"\n🔍 Buscando precios para {origin} → {destination}")
    print(f"   Rango: {start_date} hasta {end_date}")
    print(f"   Estadía: {stay_days} días")
    print(f"   Total consultas: ~{max(0, (end - current).days + 1)}\n")
    
    while current <= end:
        out_date = current.strftime("%Y-%m-%d")
        back_date = (current + timedelta(days=stay_days)).strftime("%Y-%m-%d")
        
        if datetime.strptime(back_date, "%Y-%m-%d") > end:
            break
        
        print(f"📅 Consultando: {out_date} → {back_date}")
        
        try:
            response = search_flights(origin, destination, out_date, back_date, 
                                      cookies, headers, at_token)
            min_price = get_min_price(response)
            
            search_url = build_google_flights_url(origin, destination, out_date, back_date)
            
            if min_price:
                results.append({
                    'out_date': out_date,
                    'back_date': back_date,
                    'price': min_price,
                    'url': search_url
                })
                print(f"   💰 Precio: ${min_price:,.0f} COP")
                print(f"   🔗 URL: {search_url}")
                
                if min_price < best_price:
                    best_price = min_price
                    best_dates = (out_date, back_date)
                    best_url = search_url
                    print(f"   ✨ ¡NUEVO MEJOR PRECIO! ✨")
            else:
                print(f"   ⚠️ No se encontraron precios")
        
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        time.sleep(request_interval + random.uniform(0, 1))
        current += timedelta(days=1)
    
    return best_dates, best_price, results, best_url


# NOTA: El bloque if __name__ == "__main__" ha sido ELIMINADO
# La ejecución ahora se hace desde main.py