#!/usr/bin/env python3
"""
Genera enlace público con Ngrok - Versión Simple
"""
import subprocess
import sys
import time
import urllib.request
import json
import zipfile
import platform
import os
from pathlib import Path

def descargar_ngrok():
    """Descarga Ngrok si no existe"""
    ngrok_path = Path("ngrok.exe") if platform.system() == "Windows" else Path("ngrok")
    
    if ngrok_path.exists():
        return str(ngrok_path)
    
    print("📥 Descargando Ngrok...")
    
    sistema = platform.system()
    if sistema == "Windows":
        url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip"
    elif sistema == "Darwin":
        url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-darwin-amd64.zip"
    else:
        url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.zip"
    
    try:
        zip_path = Path("ngrok.zip")
        urllib.request.urlretrieve(url, zip_path)
        
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall()
        
        zip_path.unlink()
        print("✅ Ngrok descargado")
        return str(ngrok_path)
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def obtener_enlace():
    """Obtiene el enlace público de Ngrok"""
    try:
        tiempo_espera = 0
        while tiempo_espera < 15:
            try:
                respuesta = urllib.request.urlopen("http://localhost:4040/api/tunnels", timeout=2)
                datos = json.loads(respuesta.read().decode())
                if datos.get('tunnels') and len(datos['tunnels']) > 0:
                    return datos['tunnels'][0]['public_url']
            except:
                pass
            
            time.sleep(1)
            tiempo_espera += 1
        
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    print("\n" + "=" * 75)
    print("🌹 FLORES DE AMOR - GENERADOR DE ENLACE PÚBLICO MUNDIAL 🌹")
    print("=" * 75)
    
    # Descargar Ngrok
    ngrok_path = descargar_ngrok()
    if not ngrok_path:
        print("❌ No se pudo descargar Ngrok")
        sys.exit(1)
    
    print("🚀 Iniciando Ngrok en puerto 8000...")
    
    try:
        # Iniciar Ngrok
        if platform.system() == "Windows":
            proc = subprocess.Popen(
                [ngrok_path, "http", "8000"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=subprocess.CREATE_NO_WINDOW
            )
        else:
            proc = subprocess.Popen(
                [ngrok_path, "http", "8000"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        
        print("⏳ Esperando a que Ngrok se conecte...")
        
        # Obtener enlace público
        enlace = obtener_enlace()
        
        if enlace:
            print("\n" + "=" * 75)
            print("✅ ¡ENLACE PÚBLICO GENERADO EXITOSAMENTE!")
            print("=" * 75)
            
            print("\n🔗 COMPARTE ESTE ENLACE DESDE CUALQUIER LUGAR DEL MUNDO:\n")
            print(f"   {enlace}\n")
            
            print("=" * 75)
            print("📱 CÓMO COMPARTIR:")
            print("=" * 75)
            print("\n1️⃣  COPIAR: " + enlace)
            print("\n2️⃣  ENVIAR POR:")
            print("    • WhatsApp")
            print("    • Email")
            print("    • SMS")
            print("    • Facebook, Instagram, TikTok")
            print("    • Cualquier app de mensajería")
            
            print("\n3️⃣  QUIEN LO RECIBE:")
            print("    • Abre el enlace en el navegador")
            print("    • ¡Acceso desde cualquier lugar!")
            
            print("\n" + "=" * 75)
            print("✨ CARACTERÍSTICAS:")
            print("=" * 75)
            print("   ✅ Funciona desde otra casa")
            print("   ✅ Funciona desde otro país")
            print("   ✅ iPhone y Android")
            print("   ✅ Sin VPN requerida")
            print("   ✅ Conexión segura (HTTPS)")
            
            print("\n" + "=" * 75)
            print("💡 IMPORTANTE:")
            print("=" * 75)
            print("   • Este script debe mantenerse abierto")
            print("   • El servidor HTTP debe estar corriendo")
            print("   • Tu PC necesita conexión a internet")
            print("   • Presiona Ctrl+C para detener")
            
            print("\n" + "=" * 75)
            print("🎁 ¡Tu regalo está listo para compartir! 🌹💕✨")
            print("=" * 75 + "\n")
            
            # Mantener Ngrok corriendo
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\n\n🛑 Deteniendo Ngrok...")
                proc.terminate()
                print("✅ Ngrok detenido")
        else:
            print("❌ No se pudo conectar a Ngrok")
            proc.terminate()
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
