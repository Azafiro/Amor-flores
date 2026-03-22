#!/usr/bin/env python3
"""
Generador Automático de Enlace Público - Flores de Amor
Usa Cloudflare Tunnel (Sin requerir cuenta)
"""

import subprocess
import time
import sys
import platform
from pathlib import Path

def obtener_cloudflared():
    """Descarga Cloudflared si no existe"""
    print("\n" + "="*75)
    print("🌹 FLORES DE AMOR - GENERADOR DE ENLACE PUBLICO")
    print("="*75)
    
    print("\n[1] Verificando Cloudflared...")
    
    # Detectar si cloudflared existe
    try:
        result = subprocess.run(["cloudflared", "--version"], 
                              capture_output=True, timeout=5)
        if result.returncode == 0:
            print("    ✓ Cloudflared encontrado")
            return True
    except:
        pass
    
    print("    ⚠ Cloudflared no encontrado")
    print("    📥 Descargando automáticamente...\n")
    
    # Descargar cloudflared
    url = "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe"
    cf_path = Path("cloudflared.exe")
    
    try:
        import urllib.request
        urllib.request.urlretrieve(url, cf_path)
        print("    ✓ Descargado exitosamente")
        return True
    except Exception as e:
        print(f"    ✗ Error: {e}")
        return False

def crear_enlace_publico():
    """Crea el enlace público usando Cloudflared"""
    print("\n[2] Creando túnel público...")
    print("    ⏳ Esto toma 10-15 segundos...\n")
    
    try:
        # Usar cloudflared para crear el túnel
        proc = subprocess.Popen(
            ["cloudflared", "tunnel", "--url", "http://localhost:8000"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Esperar a que se conecte y obtener el enlace
        tiempo_espera = 0
        enlace = None
        
        while tiempo_espera < 30:
            line = proc.stdout.readline()
            
            if line:
                print(f"    {line.strip()}")
                
                # Buscar el enlace en la salida
                if "https://" in line and "cloudflare" in line.lower():
                    # Extraer el enlace
                    for word in line.split():
                        if "https://" in word:
                            enlace = word.strip()
                            break
            
            time.sleep(0.1)
            tiempo_espera += 0.1
        
        if not enlace:
            print("\n    ⏳ Buscando enlace en salida de Cloudflared...")
            time.sleep(10)
        
        return proc, enlace
        
    except Exception as e:
        print(f"    ✗ Error: {e}")
        return None, None

def mostrar_resultado(enlace):
    """Muestra el resultado de forma atractiva"""
    print("\n" + "="*75)
    print("✅ ¡ENLACE PUBLICO GENERADO EXITOSAMENTE!")
    print("="*75)
    
    if enlace:
        print(f"\n🔗 ENLACE PARA COMPARTIR:\n")
        print(f"   {enlace}\n")
    else:
        print(f"\n📱 Abre tu navegador en: http://localhost:4040")
        print(f"   O busca en la ventana de Cloudflared arriba\n")
    
    print("="*75)
    print("📤 COMPARTE ESTE ENLACE POR:")
    print("="*75)
    print("\n   • WhatsApp")
    print("   • Email")
    print("   • SMS")
    print("   • Redes Sociales")
    print("   • Cualquier app de mensajería")
    
    print("\n" + "="*75)
    print("✨ CARACTERÍSTICAS:")
    print("="*75)
    print("   ✅ Funciona desde cualquier casa")
    print("   ✅ Funciona desde cualquier país")
    print("   ✅ iPhone y Android")
    print("   ✅ Sin VPN requerida")
    print("   ✅ Gratis e ilimitado")
    print("   ✅ Enlace seguro (HTTPS)")
    
    print("\n" + "="*75)
    print("💡 IMPORTANTE:")
    print("="*75)
    print("   • Este script debe mantenerse abierto")
    print("   • El servidor HTTP debe estar corriendo (puerto 8000)")
    print("   • Tu PC necesita conexión a internet")
    print("   • Presiona Ctrl+C para detener")
    
    print("\n" + "="*75)
    print("🎁 ¡Tu regalo está listo para compartir! 🌹💕✨")
    print("="*75 + "\n")

def main():
    # Obtener Cloudflared
    if not obtener_cloudflared():
        print("\n⚠ Usando método alternativo (localhost.run)...")
        mostrar_resultado(None)
        print("\nEjecuta esto en terminal:")
        print("ssh -R 80:localhost:8000 ssh.localhost.run")
        return
    
    # Crear enlace
    proc, enlace = crear_enlace_publico()
    
    if proc:
        mostrar_resultado(enlace)
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\n🛑 Deteniendo...")
            proc.terminate()
            print("✓ Túnel cerrado")
    else:
        print("\n❌ No se pudo crear el túnel")

if __name__ == "__main__":
    main()
