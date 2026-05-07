# main.py - VERSIÓN CORREGIDA
# ============================================================
# ORQUESTADOR PRINCIPAL - PUNTO DE ENTRADA DEL SISTEMA
# ============================================================

import sys
import json
import csv
import traceback
from datetime import datetime
from typing import Optional, Dict, Any

# Importar módulos del sistema
from config import SEARCH_CONFIG, VERBOSE, SAVE_INTERMEDIATE_RESULTS, RESULTADOS_JSON, RESULTADOS_CSV
from secrets import COOKIES, HEADERS, AT_TOKEN
from consultar_vuelos import find_cheapest_dates
from notifier import notify_best_deal, send_test_notification


# ============================================================
# LOGGING SIMPLE
# ============================================================
def log_message(message: str, level: str = "INFO") -> None:
    """Registra mensajes con timestamp."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    if VERBOSE or level in ["ERROR", "WARNING"]:
        print(f"[{timestamp}] [{level}] {message}")


# ============================================================
# GUARDAR RESULTADOS
# ============================================================
def save_results(all_results: list, origin: str, destination: str) -> None:
    """Guarda los resultados en JSON y CSV dentro de data/"""
    if not all_results:
        log_message("No hay resultados para guardar", "WARNING")
        return
    
    try:
        # Asegurar que el directorio existe
        RESULTADOS_JSON.parent.mkdir(parents=True, exist_ok=True)
        
        # Guardar JSON
        with open(RESULTADOS_JSON, "w", encoding="utf-8") as f:
            json.dump(all_results, f, indent=2, ensure_ascii=False)
        log_message(f"✅ JSON guardado: {RESULTADOS_JSON}")
        
        # Guardar CSV
        with open(RESULTADOS_CSV, "w", newline='', encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=['out_date', 'back_date', 'price', 'url'])
            writer.writeheader()
            writer.writerows(all_results)
        log_message(f"✅ CSV guardado: {RESULTADOS_CSV}")
        
    except Exception as e:
        log_message(f"❌ Error guardando archivos: {e}", "ERROR")


# ============================================================
# EJECUCIÓN DE BÚSQUEDA PARA UNA RUTA
# ============================================================
def run_search_for_route(origin: str, destination: str, 
                         start_date: str, end_date: str,
                         stay_days: int, max_requests_per_minute: int) -> Optional[Dict[str, Any]]:
    """Ejecuta la búsqueda para una ruta específica."""
    log_message(f"Iniciando búsqueda: {origin} → {destination}")
    log_message(f"Rango: {start_date} → {end_date}, Estadía: {stay_days} días")
    
    try:
        best_dates, best_price, all_results, best_url = find_cheapest_dates(
            origin=origin,
            destination=destination,
            start_date=start_date,
            end_date=end_date,
            cookies=COOKIES,
            headers=HEADERS,
            at_token=AT_TOKEN,
            stay_days=stay_days,
            max_requests_per_minute=max_requests_per_minute
        )
        
        if best_dates and best_price:
            log_message(f"✅ Búsqueda completada - Mejor precio: ${best_price:,.0f} COP")
            
            # Guardar resultados en archivos
            if SAVE_INTERMEDIATE_RESULTS and all_results:
                save_results(all_results, origin, destination)
            
            # Enviar notificación a Telegram
            notify_best_deal(
                origin=origin,
                destination=destination,
                best_dates=best_dates,
                best_price=best_price,
                best_url=best_url,
                all_results=all_results
            )
            
            return {
                'origin': origin,
                'destination': destination,
                'best_dates': best_dates,
                'best_price': best_price,
                'best_url': best_url,
                'total_results': len(all_results) if all_results else 0,
                'timestamp': datetime.now().isoformat()
            }
        else:
            log_message(f"⚠️ No se encontraron precios para {origin} → {destination}", "WARNING")
            return None
            
    except Exception as e:
        log_message(f"❌ Error en búsqueda {origin}→{destination}: {str(e)}", "ERROR")
        if VERBOSE:
            traceback.print_exc()
        return None


# ============================================================
# PRUEBA DE TELEGRAM
# ============================================================
def test_telegram():
    """Envía un mensaje de prueba para verificar Telegram."""
    print("\n" + "=" * 70)
    print("📱 PRUEBA DE CONEXIÓN TELEGRAM")
    print("=" * 70)
    print("Enviando mensaje de prueba...")
    
    success = send_test_notification()
    
    if success:
        print("✅ ¡Mensaje enviado! Revisa tu Telegram.")
    else:
        print("❌ Error enviando mensaje.")
        print("   Verifica que TELEGRAM_BOT_TOKEN y TELEGRAM_CHAT_ID en secrets.py sean correctos")
    
    print("=" * 70)
    return success


# ============================================================
# FUNCIÓN PRINCIPAL
# ============================================================
def main():
    """Punto de entrada principal del sistema"""
    
    print("=" * 70)
    print("✈️  GOOGLE FLIGHTS MONITOR - SISTEMA DE NOTIFICACIONES")
    print("=" * 70)
    print(f"🚀 Iniciando monitoreo de vuelos económicos")
    print(f"📅 Ejecución: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Configuración actual
    current_route = {
        'origin': SEARCH_CONFIG['origin'],
        'destination': SEARCH_CONFIG['destination'],
        'start_date': SEARCH_CONFIG['start_date'],
        'end_date': SEARCH_CONFIG['end_date'],
        'stay_days': SEARCH_CONFIG['stay_days'],
        'max_requests_per_minute': SEARCH_CONFIG['max_requests_per_minute']
    }
    
    # Ejecutar búsqueda
    result = run_search_for_route(**current_route)
    
    # Mostrar resumen final
    print("\n" + "=" * 70)
    print("📊 RESUMEN DE EJECUCIÓN")
    print("=" * 70)
    
    if result:
        print(f"\n✅ Búsqueda exitosa para {result['origin']} → {result['destination']}")
        print(f"   ✈️  Mejor precio: ${result['best_price']:,.0f} COP")
        print(f"   📅 Fechas: {result['best_dates'][0]} → {result['best_dates'][1]}")
        print(f"   📊 Total vuelos analizados: {result['total_results']}")
        
        # Mostrar ubicación de los archivos guardados
        if SAVE_INTERMEDIATE_RESULTS:
            print(f"\n📁 Archivos guardados en:")
            print(f"   - {RESULTADOS_JSON}")
            print(f"   - {RESULTADOS_CSV}")
    else:
        print("\n❌ No se encontraron ofertas o hubo errores")
    
    print("\n" + "=" * 70)
    print("✅ SISTEMA FINALIZADO")
    print("=" * 70)
    
    return 0 if result else 1


# ============================================================
# PUNTO DE ENTRADA
# ============================================================
if __name__ == "__main__":  
    sys.exit(main())