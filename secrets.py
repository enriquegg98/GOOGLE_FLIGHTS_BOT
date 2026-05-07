# secrets.py
# ============================================================
# TOKENS, COOKIES Y DATOS SENSIBLES
# ============================================================
# IMPORTANTE: Este archivo NO debe ser versionado en git
# Añadir a .gitignore: secrets.py
# ============================================================

# Cookies de sesión de Google (extraídas manualmente del navegador)
# Nota: Estas cookies expiran. Para renovarlas:
# 1. Abrir Google Flights en Chrome/Firefox
# 2. Abrir DevTools (F12) → Application/Storage → Cookies
# 3. Copiar los valores actualizados
COOKIES = {
    'HSID': 'AHc8Iqd99YUGnSyon',
    'SSID': 'AG1m7LG4TvUatfMOF',
    'APISID': '7U8Df_kGLqwmwd6Y/AZbcLle_etNrx1o12',
    'SAPISID': 'I2qPJLGmHPZEGIZ9/AYcmtR2ZeF336rrAg',
    '__Secure-1PAPISID': 'I2qPJLGmHPZEGIZ9/AYcmtR2ZeF336rrAg',
    '__Secure-3PAPISID': 'I2qPJLGmHPZEGIZ9/AYcmtR2ZeF336rrAg',
    '__Secure-BUCKET': 'CLoH',
    'SEARCH_SAMESITE': 'CgQI9Z8B',
    'SID': 'g.a0008giwErAo38wvNnGs1_rUF0rV4sQx26M-fxDU6BQ_cOk740aeu2KaELG0J47_rzO-ESSOJgACgYKATESARISFQHGX2MiqvpzbHcOx5BU3VZi5dPS6hoVAUF8yKrisoszzLfQa5VCndNx8Nq70076',
    '__Secure-1PSID': 'g.a0008giwErAo38wvNnGs1_rUF0rV4sQx26M-fxDU6BQ_cOk740aeIF5c5XMmqplrG-gj862_iwACgYKAfISARISFQHGX2MiCSHjZRVMI2RWe9xFCtXpiRoVAUF8yKoovqDNS7QIouTtd0rS6Fwi0076',
    '__Secure-3PSID': 'g.a0008giwErAo38wvNnGs1_rUF0rV4sQx26M-fxDU6BQ_cOk740aefm3UuGdhlsGXcTn7GlU_5gACgYKAbISARISFQHGX2MiyJxt8QRb0VOwh9DRo6-ekBoVAUF8yKp2x7YVzO1Uli_ynzBwpvdF0076',
    'OTZ': '8573425_76_76__76_',
    'AEC': 'AaJma5ul2wo25JPvS9HspKZcIZdmwBIjskEX16OrK9sfOLlj5nrMc-dB7gQ',
    'UULE': 'j+WzEsMTIsMTc3Njk1NTcxMTI5NzAwMCxudWxsLFs0NjQ3MjM3MSwtNzQxNzY3MTI2XSxudWxsLDUwMjIwLG51bGwsNl0=',
    'NID': '530=AeHcGwtaMaDRLC7ticMM9t7WeBDuTnAvEmEx3vVKc2cJhQRXa1B_lLHyb-EDdA6E7C_TQNDx1qjNMePbuANIU9LmnvscxTorZUv-k6zTufjkJH9A2yFNYhaFUwoxr5xreMX6FuvHnAqFjiiMSwUJzSX5KPIm3lD_GJyZKvF3y8p5LhPI9deWv7-egECEU9L99-EAGzXtemKgeo2UHmIeALP6P_1eXN_iSOULzN8u6WjUkduw38JBODtRx-x4LOiGi-PixAGhuE5Alo5MAiyyvKHrHwLmARxRVzXH8_smwkdYjDxTH1BsYOS8mjV0LKQGlmQrF5jB_HX3YugNp0QHF6FjIlW7HBbsQvfY-pMGW3lOCNgLoJHDiP5G0bZLKezx_LDRx11l2YeCp06tlc4mNkGIra1iZxKIFGThD_Zc81ze4GdHx3TnlTFZvXFCqgGf-4IvedlePk18i7pDdxUwiwNkkC-OARV4cbB-5VpnMQBh5pdry3zZsmC09_9Gu6Tx6LpLokikDW7ar2UYyWBAfgXpjE3IPLJUSeTMIRj5ddQrxhSablTMXW17mrj07qf3j1gNRmeCIyGmKL3oFO0EBpzaHZMmGeS2tVPv3CkvkrCQPGWZtku2C39qb89esG8dzTWq0Fga4LOMmSBD73Sa5EqfSQ4eC8ummLNKSGx8FIVt2mrOIx10xYsk7MBmkH_rdViAExK-sMpGIORmFFdhVXw_SIqhJjEmRVdOVyUzHIZPeRL8GbglWMllHLmNFprSo6eU82GW7uEMaYGyRbskcKzB52ZkAP4e97s',
    '__Secure-1PSIDTS': 'sidts-CjYBWhotCRiI8CUc2tHBYSi-6y8gsoylReE4WydNSDjIa37uf1A8LFnk2wcm7eGtJPt-bSCANrgQAA',
    '__Secure-1PSIDRTS': 'sidts-CjYBWhotCRiI8CUc2tHBYSi-6y8gsoylReE4WydNSDjIa37uf1A8LFnk2wcm7eGtJPt-bSCANrgQAA',
    '__Secure-3PSIDTS': 'sidts-CjYBWhotCRiI8CUc2tHBYSi-6y8gsoylReE4WydNSDjIa37uf1A8LFnk2wcm7eGtJPt-bSCANrgQAA',
    '__Secure-3PSIDRTS': 'sidts-CjYBWhotCRiI8CUc2tHBYSi-6y8gsoylReE4WydNSDjIa37uf1A8LFnk2wcm7eGtJPt-bSCANrgQAA',
    'SIDCC': 'AKEyXzUqf4WEaFaBxlOlxqWeJZwXz5xzKxLeynYx05wjDa3RhIbkIsmntdCPAvMLHBFZk7XRkj8',
    '__Secure-1PSIDCC': 'AKEyXzW0xOklVaQ_AeYZazir3gj1lk5AS_CwLCscCT2Aj1BtZF5pcOkH30jUXfuh4DiyyHR_-QAR',
    '__Secure-3PSIDCC': 'AKEyXzXNldqsjKGlWWDU6dKBXffn0C6_t2V-tsdfxeXnl9PsnH0UdyG5HM6Zk8G5Q7u7jSGg1UY',
}

# Headers HTTP estándar (simulan navegador real)
HEADERS = {
    'accept': '*/*',
    'accept-language': 'es-ES,es;q=0.9,en;q=0.8',
    'cache-control': 'no-cache',
    'content-type': 'application/x-www-form-urlencoded;charset=UTF-8',
    'origin': 'https://www.google.com',
    'pragma': 'no-cache',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
}

# Token AT (authentication token) para la API interna de Google Flights
# Formato: "ACHY1VBneAydgv1f_hg4doGcItdv:timestamp"
AT_TOKEN = "ACHY1VBneAydgv1f_hg4doGcItdv:1776969726823"

# ============================================================
# INSTRUCCIONES PARA RENOVAR CREDENCIALES:
# ============================================================
# 1. Abrir Chrome/Edge, ir a https://www.google.com/travel/flights
# 2. Abrir DevTools (F12) → Application/Storage → Cookies → https://www.google.com
# 3. Copiar valores actualizados al diccionario COOKIES
# 4. Buscar 'at_token' en Network tab mientras se hace una búsqueda de vuelos
# 5. Actualizar AT_TOKEN con el valor encontrado en la request
# 6. Guardar archivo y reiniciar el bot



# ============================================================
# TELEGRAM CONFIGURACIÓN (NUEVO)
# ============================================================
TELEGRAM_BOT_TOKEN = "8733520043:AAEPvsQwqiAvPT4ms8Km0zOBONgHW_NjZI4"  # Reemplaza con tu token
TELEGRAM_CHAT_ID = 8386958718  # Reemplaza con tu Chat ID