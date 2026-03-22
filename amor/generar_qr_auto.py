#!/usr/bin/env python3
"""
Generador Automático de Código QR para Flores de Amor
"""

import qrcode
import socket
import os
from pathlib import Path

def obtener_ip_local():
    """Obtiene la IP local de la computadora"""
    try:
        # Conectar a un socket para obtener la IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

def generar_qr():
    print("=" * 60)
    print("🌹 Generador Automático de Código QR 🌹")
    print("=" * 60)
    
    # Obtener IP automáticamente
    ip = obtener_ip_local()
    puerto = "8000"
    
    # Crear la URL completa
    url = f"http://{ip}:{puerto}"
    
    print(f"\n✅ IP Detectada: {ip}")
    print(f"🔧 Puerto: {puerto}")
    print(f"📱 URL: {url}")
    print(f"\n✨ Generando código QR...")
    
    try:
        # Crear el código QR
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=5,
        )
        qr.add_data(url)
        qr.make(fit=True)
        
        # Crear la imagen
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Guardar la imagen
        output_path = Path(__file__).parent / "codigo_qr.png"
        img.save(output_path)
        
        print(f"\n🎉 ¡Código QR generado exitosamente!")
        print(f"📁 Archivo: {output_path}")
        print(f"\n💡 Instrucciones:")
        print(f"   1. Escanea el código QR con tu móvil")
        print(f"   2. Se abrirá la URL: {url}")
        print(f"   3. ¡Comparte el amor! 💕")
        print(f"\n📲 También puedes compartir este enlace:")
        print(f"   {url}")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    generar_qr()
