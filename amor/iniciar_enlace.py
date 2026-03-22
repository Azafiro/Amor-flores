#!/usr/bin/env python3
import subprocess
import time
import sys
import urllib.request
import json
from pathlib import Path

def main():
    print("\n" + "="*70)
    print("FLORES DE AMOR - GENERADOR DE ENLACE PUBLICO")
    print("="*70)
    
    # Descargar si es necesario
    print("\n1. Preparando Ngrok...")
    
    ngrok_exe = Path("ngrok.exe")
    if not ngrok_exe.exists():
        print("   Descargando Ngrok (esto toma 30 segundos)...")
        try:
            import zipfile
            url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip"
            urllib.request.urlretrieve(url, "ngrok.zip")
            with zipfile.ZipFile("ngrok.zip") as z:
                z.extractall()
            Path("ngrok.zip").unlink()
            print("   ✓ Ngrok descargado")
        except Exception as e:
            print(f"   ERROR: {e}")
            return False
    else:
        print("   ✓ Ngrok encontrado")
    
    # Iniciar Ngrok
    print("\n2. Iniciando Ngrok...")
    try:
        proc = subprocess.Popen(
            ["ngrok", "http", "8000"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        time.sleep(4)
        print("   ✓ Ngrok iniciado")
    except Exception as e:
        print(f"   ERROR: {e}")
        return False
    
    # Obtener enlace
    print("\n3. Obteniendo enlace público...")
    try:
        resp = urllib.request.urlopen("http://localhost:4040/api/tunnels")
        data = json.loads(resp.read())
        enlace = data['tunnels'][0]['public_url']
        print("   ✓ Enlace obtenido")
    except Exception as e:
        print(f"   ERROR: {e}")
        print("   Intenta abrir: http://localhost:4040 manualmente")
        time.sleep(30)
        return False
    
    # Mostrar resultado
    print("\n" + "="*70)
    print("✅ ENLACE PÚBLICO LISTO!")
    print("="*70)
    
    print(f"\n🔗 COMPARTE ESTE ENLACE:\n")
    print(f"   {enlace}\n")
    
    print("Se puede compartir por:")
    print("  • WhatsApp")
    print("  • Email")
    print("  • SMS")
    print("  • Redes Sociales")
    print("  • Cualquier app de mensajería")
    
    print(f"\n✨ Funciona desde cualquier lugar del mundo!")
    print(f"✨ iPhone y Android")
    print(f"✨ Sin VPN requerida")
    
    print(f"\n⏳ Este enlace funcionará mientras este script esté abierto...")
    print("   Presiona Ctrl+C cuando termines\n")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nCerrando...")
        proc.terminate()
        print("✓ Ngrok detenido")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
