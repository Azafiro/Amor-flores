#!/usr/bin/env python3
"""
Generador de Código QR para Flores de Amor
Instala primero: pip install qrcode[pil]
"""

import qrcode
import os
from pathlib import Path

def generar_qr():
    print("=" * 60)
    print("🌹 Generador de Código QR - Flores de Amor 🌹")
    print("=" * 60)
    
    # Obtener la IP del usuario
    ip = input("\n📱 Ingresa tu dirección IP local (ej: 192.168.1.100): ").strip()
    
    if not ip:
        ip = "localhost"
    
    puerto = input("🔧 Ingresa el puerto (presiona Enter para 8000): ").strip()
    if not puerto:
        puerto = "8000"
    
    # Crear la URL completa
    url = f"http://{ip}:{puerto}"
    
    print(f"\n✅ Generando código QR para: {url}")
    
    try:
        # Crear el código QR
        qr = qrcode.QR(version=1, box_size=10, border=5)
        qr.add_data(url)
        qr.make(fit=True)
        
        # Crear la imagen
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Guardar la imagen
        output_path = Path(__file__).parent / "codigo_qr.png"
        img.save(output_path)
        
        print(f"✨ ¡Código QR generado exitosamente!")
        print(f"📁 Guardado en: {output_path}")
        print(f"\n💡 Instrucciones:")
        print(f"   1. Asegúrate de que el servidor está corriendo")
        print(f"   2. Escanea el código QR con tu móvil")
        print(f"   3. ¡Comparte el amor! 💕")
        
    except ImportError:
        print("\n❌ Error: Se requiere la librería 'qrcode'")
        print("📥 Instálala con:")
        print("   pip install qrcode[pil]")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    generar_qr()
