#!/usr/bin/env python3
"""
Generador de Enlace Público - Versión Simplificada
"""

import subprocess
import socket
import time
import json
import urllib.request
from pathlib import Path

def descargar_ngrok():
    """Descarga Ngrok si no está instalado"""
    print("🔄 Descargando Ngrok...")
    
    # Detectar sistema operativo
    import platform
    sistema = platform.system()
    
    if sistema == "Windows":
        url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip"
        nombre_archivo = "ngrok.zip"
    elif sistema == "Darwin":  # macOS
        url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-darwin-amd64.zip"
        nombre_archivo = "ngrok.zip"
    else:  # Linux
        url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.zip"
        nombre_archivo = "ngrok.zip"
    
    ruta_descarga = Path(__file__).parent / nombre_archivo
    
    try:
        urllib.request.urlretrieve(url, ruta_descarga)
        print(f"✅ Ngrok descargado en: {ruta_descarga}")
        
        # Descomprimir
        import zipfile
        with zipfile.ZipFile(ruta_descarga, 'r') as zip_ref:
            zip_ref.extractall(Path(__file__).parent)
        
        ruta_descarga.unlink()  # Eliminar zip
        print("✅ Ngrok descomprimido")
        
        return True
    except Exception as e:
        print(f"❌ Error descargando Ngrok: {e}")
        return False

def obtener_enlace_publico():
    """Obtiene el enlace público de Ngrok"""
    try:
        # Esperar a que Ngrok se inicie
        time.sleep(2)
        
        # Conectar a la API de Ngrok
        url = "http://localhost:4040/api/tunnels"
        respuesta = urllib.request.urlopen(url)
        datos = json.loads(respuesta.read().decode())
        
        if datos['tunnels']:
            enlace = datos['tunnels'][0]['public_url']
            return enlace
        return None
    except Exception as e:
        print(f"Error obteniendo enlace: {e}")
        return None

def iniciar_ngrok():
    """Inicia Ngrok en segundo plano"""
    ngrok_path = Path(__file__).parent / "ngrok"
    
    if not ngrok_path.exists():
        print("⚠️  Ngrok no encontrado. Descargando...")
        if not descargar_ngrok():
            print("❌ No se pudo descargar Ngrok")
            return None
    
    print("🚀 Iniciando Ngrok...")
    
    try:
        # Iniciar Ngrok en segundo plano
        import platform
        if platform.system() == "Windows":
            subprocess.Popen([str(ngrok_path), "http", "8000"], 
                           stdout=subprocess.DEVNULL, 
                           stderr=subprocess.DEVNULL)
        else:
            subprocess.Popen([str(ngrok_path), "http", "8000"],
                           stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL)
        
        print("✅ Ngrok iniciado")
        time.sleep(3)
        
        enlace = obtener_enlace_publico()
        return enlace
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def generar_enlace_compartible():
    """Genera un enlace público compartible"""
    print("\n" + "=" * 70)
    print("🌹 FLORES DE AMOR - ENLACE PÚBLICO MUNDIAL 🌹")
    print("=" * 70)
    
    enlace_publico = iniciar_ngrok()
    
    if enlace_publico:
        print(f"\n✅ ¡ENLACE PÚBLICO GENERADO!")
        print(f"\n🔗 COMPARTE ESTE ENLACE DESDE CUALQUIER CASA:")
        print(f"\n   {enlace_publico}")
        print(f"\n" + "=" * 70)
        print("📱 CÓMO COMPARTIR:")
        print("=" * 70)
        print(f"\n1️⃣  COPIAR ENLACE:")
        print(f"   {enlace_publico}")
        
        print(f"\n2️⃣  ENVIAR POR:")
        print(f"   • WhatsApp: {enlace_publico}")
        print(f"   • Email: Copia el enlace")
        print(f"   • SMS: {enlace_publico}")
        print(f"   • Facebook: {enlace_publico}")
        print(f"   • Instagram: {enlace_publico}")
        
        print(f"\n3️⃣  CUALQUIER PERSONA DESDE CUALQUIER LUGAR:")
        print(f"   • Desde otra casa ✅")
        print(f"   • Desde otra ciudad ✅")
        print(f"   • Desde otro país ✅")
        print(f"   • iPhone o Android ✅")
        
        print(f"\n4️⃣  SOLO COPIAR Y PEGAR EN EL NAVEGADOR")
        
        print(f"\n" + "=" * 70)
        print("💡 NOTA IMPORTANTE:")
        print("=" * 70)
        print(f"   • El servidor debe estar corriendo (python -m http.server 8000)")
        print(f"   • Este script debe mantenerse abierto")
        print(f"   • El enlace es válido mientras Ngrok esté corriendo")
        print(f"\n" + "=" * 70)
        
        # Crear archivo HTML con el enlace
        crear_archivo_enlace_publico(enlace_publico)
        
        # Mantener Ngrok corriendo
        print("\n✨ Ngrok está corriendo. Presiona Ctrl+C para detener.\n")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\n🛑 Ngrok detenido.")
            sys.exit(0)
    else:
        print("❌ No se pudo obtener el enlace público")
        sys.exit(1)

def crear_archivo_enlace_publico(enlace_publico):
    """Crea un archivo HTML con el enlace público para fácil acceso"""
    
    html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Flores de Amor - Enlace Global</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }}
        
        .container {{
            background: white;
            border-radius: 20px;
            padding: 40px;
            max-width: 700px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
            text-align: center;
        }}
        
        h1 {{
            color: #764ba2;
            margin-bottom: 10px;
            font-size: 2.5em;
        }}
        
        .emoji {{
            font-size: 3em;
            margin-bottom: 20px;
        }}
        
        .subtitle {{
            color: #666;
            margin-bottom: 30px;
            font-size: 1.1em;
        }}
        
        .enlace-box {{
            background: #f0f0f0;
            border: 3px dashed #667eea;
            border-radius: 10px;
            padding: 30px;
            margin: 20px 0;
            word-break: break-all;
        }}
        
        .enlace {{
            font-size: 1.3em;
            color: #667eea;
            text-decoration: none;
            font-weight: bold;
            cursor: pointer;
        }}
        
        .enlace:hover {{
            color: #764ba2;
        }}
        
        .badge {{
            display: inline-block;
            background: #28a745;
            color: white;
            padding: 8px 16px;
            border-radius: 20px;
            margin-top: 20px;
            font-weight: bold;
        }}
        
        .button-group {{
            display: flex;
            gap: 10px;
            margin-top: 30px;
            flex-wrap: wrap;
            justify-content: center;
        }}
        
        button {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 1em;
            font-weight: bold;
            transition: transform 0.3s ease;
        }}
        
        button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }}
        
        button:active {{
            transform: translateY(0);
        }}
        
        .copy-feedback {{
            display: none;
            color: #28a745;
            margin-top: 10px;
            font-weight: bold;
            font-size: 1.1em;
        }}
        
        .copy-feedback.show {{
            display: block;
            animation: fadeOut 2s ease-in-out;
        }}
        
        @keyframes fadeOut {{
            0% {{ opacity: 1; }}
            70% {{ opacity: 1; }}
            100% {{ opacity: 0; }}
        }}
        
        .instrucciones {{
            background: #f9f9f9;
            border-left: 4px solid #28a745;
            padding: 20px;
            margin-top: 30px;
            text-align: left;
            border-radius: 5px;
        }}
        
        .instrucciones h3 {{
            color: #667eea;
            margin-bottom: 15px;
        }}
        
        .instrucciones ol {{
            margin-left: 20px;
            color: #555;
        }}
        
        .instrucciones li {{
            margin-bottom: 10px;
            line-height: 1.6;
        }}
        
        .mundo {{
            font-size: 2em;
            margin: 20px 0;
        }}
        
        .feature-list {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 15px;
            margin-top: 20px;
        }}
        
        .feature {{
            background: #f0f0f0;
            padding: 15px;
            border-radius: 10px;
            font-size: 0.95em;
        }}
        
        .feature-emoji {{
            font-size: 1.5em;
            margin-right: 5px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="emoji">🌹</div>
        <h1>Flores de Amor</h1>
        <p class="subtitle">¡Un regalo para compartir desde cualquier lugar!</p>
        
        <div class="mundo">🌍 🌎 🌏</div>
        
        <div class="enlace-box">
            <a href="{enlace_publico}" class="enlace" id="enlace">{enlace_publico}</a>
            <div class="badge">✅ Enlace Público Activo</div>
        </div>
        
        <div class="button-group">
            <button onclick="copiarEnlace()">📋 Copiar Enlace</button>
            <button onclick="abrirEnlace()">🌐 Abrir</button>
            <button onclick="compartir()">📤 Compartir</button>
        </div>
        
        <div class="copy-feedback" id="feedback"></div>
        
        <div class="feature-list">
            <div class="feature">
                <span class="feature-emoji">✅</span> Funciona desde otra casa
            </div>
            <div class="feature">
                <span class="feature-emoji">✅</span> Válido en cualquier país
            </div>
            <div class="feature">
                <span class="feature-emoji">✅</span> iPhone y Android
            </div>
            <div class="feature">
                <span class="feature-emoji">✅</span> Sin necesidad de VPN
            </div>
        </div>
        
        <div class="instrucciones">
            <h3>🎁 Cómo Compartir tu Regalo:</h3>
            <ol>
                <li><strong>Copia el enlace:</strong> Haz clic en "Copiar Enlace"</li>
                <li><strong>Comparte por:</strong> WhatsApp, Email, SMS, Red Social</li>
                <li><strong>Quien lo recibe:</strong> Copia el enlace en cualquier navegador</li>
                <li><strong>¡Disfruta!</strong> Accede desde cualquier lugar del mundo</li>
            </ol>
            
            <h3 style="margin-top: 20px;">💡 Funcionará mientras:</h3>
            <ul>
                <li style="margin-left: 20px; margin-bottom: 8px;">✓ El script esté ejecutándose</li>
                <li style="margin-left: 20px; margin-bottom: 8px;">✓ El servidor HTTP esté corriendo</li>
                <li style="margin-left: 20px;">✓ Tu computadora tenga internet</li>
            </ul>
        </div>
    </div>
    
    <script>
        function copiarEnlace() {{
            const enlace = "{enlace_publico}";
            navigator.clipboard.writeText(enlace).then(() => {{
                mostrarMensaje('✓ ¡Enlace copiado! Cómpartelo ahora 💕');
            }}).catch(() => {{
                const input = document.createElement('input');
                input.value = enlace;
                document.body.appendChild(input);
                input.select();
                document.execCommand('copy');
                document.body.removeChild(input);
                mostrarMensaje('✓ ¡Enlace copiado! Cómpartelo ahora 💕');
            }});
        }}
        
        function abrirEnlace() {{
            window.open("{enlace_publico}", '_blank');
        }}
        
        function compartir() {{
            const enlace = "{enlace_publico}";
            const texto = "🌹 Flores de Amor - ¡Un regalo especial para ti! Haz clic en cada flor y recibe mensajes de amor. 💕 ¡Accede desde cualquier lugar del mundo!";
            
            if (navigator.share) {{
                navigator.share({{
                    title: 'Flores de Amor ❤️',
                    text: texto,
                    url: enlace
                }}).catch(err => console.log('Error:', err));
            }} else {{
                const mensaje = encodeURIComponent(texto + "\\n" + enlace);
                window.open("https://wa.me/?text=" + mensaje, '_blank');
            }}
        }}
        
        function mostrarMensaje(msg) {{
            const feedback = document.getElementById('feedback');
            feedback.textContent = msg;
            feedback.classList.add('show');
            setTimeout(() => {{
                feedback.classList.remove('show');
            }}, 2500);
        }}
        
        document.getElementById('enlace').addEventListener('click', function(e) {{
            e.preventDefault();
            window.location.href = "{enlace_publico}";
        }});
    </script>
</body>
</html>
"""
    
    archivo_enlace = Path(__file__).parent / "enlace_publico.html"
    with open(archivo_enlace, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"\n📄 Archivo creado: enlace_publico.html")
    print(f"   Abre este archivo para compartir fácilmente con un clic")

if __name__ == "__main__":
    generar_enlace_compartible()
