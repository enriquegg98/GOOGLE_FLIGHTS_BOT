# notifier.py - VERSIÓN COMPLETA (ya la tienes correcta)
# ============================================================
# SISTEMA DE NOTIFICACIONES VÍA TELEGRAM
# ============================================================

import json
import requests
from datetime import datetime
from typing import Optional, Dict, Any

# Importar configuración
from config import PRICE_DROP_THRESHOLD_PERCENT, NOTIFICACIONES_JSON

# Importar secretos de Telegram
from secrets import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID


# ============================================================
# TELEGRAM API - ENVÍO DE MENSAJES
# ============================================================
def send_telegram_message(message: str) -> bool:
    """
    Envía un mensaje a Telegram.
    
    Args:
        message: Texto del mensaje a enviar
    
    Returns:
        bool: True si se envió correctamente
    """
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("⚠️ Telegram no configurado (faltan TOKEN o CHAT_ID)")
        return False
    
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        return True
    except Exception as e:
        print(f"❌ Error enviando mensaje a Telegram: {e}")
        return False


# ============================================================
# GESTIÓN DE NOTIFICACIONES (DEDUPLICACIÓN)
# ============================================================
def load_notification_state() -> Dict[str, Any]:
    """Carga el estado de notificaciones desde notificaciones.json."""
    if NOTIFICACIONES_JSON.exists():
        try:
            with open(NOTIFICACIONES_JSON, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}


def save_notification_state(state: Dict[str, Any]) -> None:
    """Guarda el estado de notificaciones a notificaciones.json."""
    NOTIFICACIONES_JSON.parent.mkdir(parents=True, exist_ok=True)
    
    with open(NOTIFICACIONES_JSON, 'w', encoding='utf-8') as f:
        json.dump(state, f, indent=2, ensure_ascii=False)


def should_notify(route_key: str, current_price: int, 
                  price_change_percent: float = None) -> tuple[bool, str]:
    """
    Determina si debemos enviar notificación para esta oferta.
    """
    if price_change_percent is None:
        price_change_percent = PRICE_DROP_THRESHOLD_PERCENT
    
    state = load_notification_state()
    
    if route_key not in state:
        reason = "✈️ Primera oferta para esta ruta/fecha"
        return True, reason
    
    last_price = state[route_key].get("last_price", 0)
    best_price_ever = state[route_key].get("best_price_ever", current_price)
    
    # Calcular mejora respecto al mejor precio histórico
    if best_price_ever > 0 and current_price < best_price_ever:
        improvement = ((best_price_ever - current_price) / best_price_ever) * 100
        if improvement >= price_change_percent:
            reason = f"📉 ¡BAJÓ {improvement:.1f}%! (${best_price_ever:,.0f} → ${current_price:,.0f})"
            return True, reason
    
    if current_price < last_price:
        drop = ((last_price - current_price) / last_price) * 100
        if drop >= price_change_percent:
            reason = f"📉 Bajó {drop:.1f}% (${last_price:,.0f} → ${current_price:,.0f})"
            return True, reason
    
    reason = f"ℹ️ Sin cambio significativo (actual: ${current_price:,.0f}, mejor histórico: ${best_price_ever:,.0f})"
    return False, reason


def update_notification_state(route_key: str, current_price: int, 
                              best_dates: tuple, url: str) -> None:
    """Actualiza el estado después de enviar una notificación."""
    state = load_notification_state()
    
    if route_key not in state:
        state[route_key] = {}
    
    state[route_key].update({
        "last_price": current_price,
        "last_notified_at": datetime.now().isoformat(),
        "best_price_ever": min(state[route_key].get("best_price_ever", current_price), current_price),
        "best_dates": best_dates,
        "best_url": url
    })
    
    save_notification_state(state)


# ============================================================
# NOTIFICACIÓN DE MEJOR OFERTA
# ============================================================
def notify_best_deal(origin: str, destination: str, 
                     best_dates: tuple, best_price: int, 
                     best_url: str, all_results: list = None) -> bool:
    """
    Notifica la mejor oferta encontrada por Telegram.
    """
    out_date, back_date = best_dates
    route_key = f"{origin}-{destination}-{out_date}"
    
    # Verificar si debemos notificar
    should_send, reason = should_notify(route_key, best_price)
    
    if not should_send:
        print(f"   📝 {reason} - No se envió notificación")
        return False
    
    # Construir mensaje formateado para Telegram
    message = f"""✈️ <b>¡MEJOR OFERTA ENCONTRADA!</b>

📍 <b>{origin}</b> → <b>{destination}</b>
📅 Salida: <code>{out_date}</code>
📅 Regreso: <code>{back_date}</code>
💰 <b>Precio: ${best_price:,.0f} COP</b>

{reason}

🔗 <a href="{best_url}">Ver en Google Flights</a>"""
    
    # Enviar a Telegram
    success = send_telegram_message(message)
    
    # También mostrar en consola (por si acaso)
    print("\n" + "=" * 70)
    if success:
        print("📱 NOTIFICACIÓN TELEGRAM ENVIADA")
    else:
        print("❌ FALLO AL ENVIAR NOTIFICACIÓN TELEGRAM")
    print("=" * 70)
    print(message)
    print("=" * 70)
    
    # Actualizar estado si se envió
    if success:
        update_notification_state(route_key, best_price, best_dates, best_url)
    
    return success


# ============================================================
# NOTIFICACIÓN DE PRUEBA
# ============================================================
def send_test_notification() -> bool:
    """
    Envía un mensaje de prueba para verificar la configuración de Telegram.
    """
    message = """✅ <b>GOOGLE FLIGHTS MONITOR - PRUEBA</b>

Tu bot está funcionando correctamente.

🚀 El sistema monitoreará vuelos y te enviará alertas cuando encuentre ofertas.

📅 Próxima búsqueda: según configuración en config.py
"""
    return send_telegram_message(message)