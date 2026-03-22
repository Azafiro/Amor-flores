#!/usr/bin/env python3
"""
Generador Automático de Enlace - Flowers of Love
Usa localhost.run (Sin instalaciones requeridas)
"""

import subprocess
import sys
import time
import platform
from pathlib import Path

def crear_enlace_localhost_run():
    """Crea enlace usando ssh localhost.run"""
    print("\n" + "="*75)
    print("🌹 FLORES DE AMOR - ENLACE PUBLICO AUTOMATICO")
    print("="*75)
    
    print("\n[☆] Preparando túnel público (localhost.run)...")
    print("    Este método NO requiere descargas\n")
    
    # Comando SSH para localhost.run
    comando = "ssh -R 80:localhost:8000 ssh.localhost.run"
    
    print(f"[1] Ejecutando: {comando}\n")
    print("    Esperando conexión (5-10 segundos)...\n")
    
    try:
        # Ejecutar SSH
        proc = subprocess.Popen(
            comando,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )
        
        enlace_encontrado = False
        tiempo_espera = 0
        enlace = None
        
        # Leer la salida línea por línea
        while tiempo_espera < 30:
            try:
                line = proc.stdout.readline(timeout=1)
                
                if line:
                    print(f"    {line.strip()}")
                    
                    # Buscar el enlace en formatos comunes
                    if "https://" in line or "http://" in line:
                        if "localhost.run" in line or "lhr" in line:
                            # Extraer URL
                            partes = line.split()
                            for parte in partes:
                                if "https://" in parte or "http://" in parte:
                                    enlace = parte.strip()
                                    enlace_encontrado = True
                                    break
                    
                    # Otras líneas clave
                    if "Forwarding" in line or "Connection" in line:
                        enlace_encontrado = True
                
                if enlace_encontrado:
                    time.sleep(2)
                    break
                
                tiempo_espera += 1
                time.sleep(1)
                
            except:
                tiempo_espera += 1
                time.sleep(1)
        
        return proc, enlace
        
    except Exception as e:
        print(f"    ✗ Error: {e}")
        return None, None

def mostrar_resultado_final(enlace):
    """Muestra el resultado de forma profesional"""
    print("\n\n" + "="*75)
    print("✅ ¡ENLACE PUBLICO LISTO PARA COMPARTIR!")
    print("="*75)
    
    if enlace:
        print(f"\n🔗 TU ENLACE:\n")
        print(f"   {enlace}\n")
    else:
        print(f"\n📱 Busca en la salida arriba el enlace que comienza con:")
        print(f"   https://xxxx.lhr.localhost.run\n")
        print(f"   O revisa la línea que dice 'Forwarding'\n")
    
    print("="*75)
    print("🎯 PASOS PARA COMPARTIR:")
    print("="*75)
    
    print("\n1️⃣  COPIA tu enlace (está arriba)")
    print("\n2️⃣  ENVÍA por:")
    print("    📱 WhatsApp")
    print("    📧 Email")
    print("    💬 SMS")
    print("    🔗 Redes Sociales")
    
    print("\n3️⃣  QUIEN LO RECIBA:")
    print("    • Abre el enlace en el navegador")
    print("    • ¡Accede a Flores de Amor! 🌹")
    
    print("\n" + "="*75)
    print("✨ VENTAJAS:")
    print("="*75)
    print("   ✅ Funciona desde otra casa")
    print("   ✅ Funciona desde otro país")
    print("   ✅ iPhone y Android")
    print("   ✅ Sin VPN")
    print("   ✅ Gratis")
    print("   ✅ Siempre disponible")
    
    print("\n" + "="*75)
    print("⚠️  MANTÉN ESTO ABIERTO:")
    print("="*75)
    print("   • Este script debe estar corriendo")
    print("   • El servidor (puerto 8000) activo")
    print("   • Tu PC conectada a internet")
    print("   • Presiona Ctrl+C para detener")
    
    print("\n" + "="*75)
    print("🎁 ¡Tu regalo está listo! 🌹💕✨")
    print("="*75 + "\n")

def main():
    proc, enlace = crear_enlace_localhost_run()
    
    if proc:
        mostrar_resultado_final(enlace)
        
        print("🔴 Estado: ACTIVO")
        print("   Esperando conexiones...\n")
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\n🛑 Cerrando túnel...")
            proc.terminate()
            time.sleep(1)
            print("✓ Túnel cerrado")
            print("✓ Script finalizado")
    else:
        print("\n❌ No se pudo crear el túnel")
        
        print("\nIntenta manualmente en terminal:")
        print("\n   ssh -R 80:localhost:8000 ssh.localhost.run\n")

if __name__ == "__main__":
    main()
