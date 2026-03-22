#!/usr/bin/env python3
"""
Generador de Enlace Directo para Flores de Amor
Muestra el enlace para acceder desde móvil (iPhone y Android)
"""

import socket
import webbrowser
from pathlib import Path

def obtener_ip_local():
    """Obtiene la IP local de la computadora"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

def generar_enlace_compartible():
    print("\n" + "=" * 70)
    print("🌹 FLORES DE AMOR - ENLACE PARA MÓVIL 🌹")
    print("=" * 70)
    
    # Obtener IP automáticamente
    ip = obtener_ip_local()
    puerto = "8000"
    url = f"http://{ip}:{puerto}"
    
    print(f"\n✅ TU IP LOCAL: {ip}")
    print(f"🔧 PUERTO: {puerto}")
    print(f"\n📱 ENLACE PARA TU MÓVIL:")
    print(f"   {url}")
    print(f"\n" + "=" * 70)
    print("🌐 INSTRUCCIONES PARA COMPARTIR:")
    print("=" * 70)
    
    print(f"\n1️⃣  COPIAR ENLACE:")
    print(f"   {url}")
    
    print(f"\n2️⃣  COMPARTIR EN:")
    print(f"   • WhatsApp: {url}")
    print(f"   • Email: Abre tu email y pega: {url}")
    print(f"   • SMS: Envía: {url}")
    print(f"   • Messenger: {url}")
    
    print(f"\n3️⃣  EN EL MÓVIL:")
    print(f"   • iPhone: Abre Safari y copia el enlace")
    print(f"   • Android: Abre Chrome y copia el enlace")
    
    print(f"\n4️⃣  O SIMPLEMENTE TOCA EL ENLACE:")
    print(f"   {url}")
    
    print(f"\n💡 NOTA: Asegúrate de que:")
    print(f"   ✓ El servidor esté corriendo (python -m http.server 8000)")
    print(f"   ✓ Tu móvil esté en la misma red WiFi")
    print(f"   ✓ No haya espacios ni caracteres raros en el enlace")
    
    print(f"\n" + "=" * 70)
    
    # Crear archivo HTML con enlaces para fácil acceso
    crear_archivo_enlaces(ip, puerto, url)

def crear_archivo_enlaces(ip, puerto, url):
    """Crea un archivo HTML con el enlace para copiar fácilmente"""
    
    html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Flores de Amor - Enlace Móvil</title>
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
            max-width: 600px;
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
            border: 3px solid #667eea;
            border-radius: 10px;
            padding: 20px;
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
            border-left: 4px solid #667eea;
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
        
        .dispositivos {{
            display: flex;
            gap: 15px;
            justify-content: center;
            margin-top: 20px;
            flex-wrap: wrap;
        }}
        
        .dispositivo {{
            background: #f0f0f0;
            padding: 15px 20px;
            border-radius: 10px;
            flex: 1;
            min-width: 120px;
        }}
        
        .dispositivo-emoji {{
            font-size: 2em;
            margin-bottom: 5px;
        }}
        
        .dispositivo-nombre {{
            font-weight: bold;
            color: #667eea;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="emoji">🌹</div>
        <h1>Flores de Amor</h1>
        <p class="subtitle">Comparte esta URL con tu móvil</p>
        
        <div class="enlace-box">
            <a href="{url}" class="enlace" id="enlace">{url}</a>
        </div>
        
        <div style="font-size: 0.9em; color: #666; margin: 15px 0;">
            <strong>IP:</strong> {ip} | <strong>Puerto:</strong> {puerto}
        </div>
        
        <div class="button-group">
            <button onclick="copiarEnlace()">📋 Copiar Enlace</button>
            <button onclick="abrirEnlace()">🌐 Abrir en Navegador</button>
            <button onclick="compartir()">📤 Compartir</button>
        </div>
        
        <div class="copy-feedback" id="feedback">✓ ¡Enlace copiado!</div>
        
        <div class="dispositivos">
            <div class="dispositivo">
                <div class="dispositivo-emoji">📱</div>
                <div class="dispositivo-nombre">iPhone</div>
                <small>Safari</small>
            </div>
            <div class="dispositivo">
                <div class="dispositivo-emoji">🤖</div>
                <div class="dispositivo-nombre">Android</div>
                <small>Chrome</small>
            </div>
        </div>
        
        <div class="instrucciones">
            <h3>📋 Cómo Acceder:</h3>
            <ol>
                <li><strong>Opción 1:</strong> Copia el enlace y ábrelo en tu móvil</li>
                <li><strong>Opción 2:</strong> Haz clic directo en el enlace desde tu móvil</li>
                <li><strong>Opción 3:</strong> Usa el botón "Compartir" para enviar por WhatsApp, Email, etc.</li>
            </ol>
            
            <h3 style="margin-top: 20px;">✅ Requisitos:</h3>
            <ul>
                <li style="margin-left: 20px; margin-bottom: 8px;">✓ Tu móvil debe estar en la misma red WiFi</li>
                <li style="margin-left: 20px; margin-bottom: 8px;">✓ El servidor debe estar corriendo</li>
                <li style="margin-left: 20px;">✓ Abre el navegador en tu móvil (Safari o Chrome)</li>
            </ul>
        </div>
    </div>
    
    <script>
        function copiarEnlace() {{
            const enlace = "{url}";
            navigator.clipboard.writeText(enlace).then(() => {{
                mostrarMensaje('✓ ¡Enlace copiado al portapapeles!');
            }}).catch(() => {{
                // Fallback para navegadores antiguos
                const input = document.createElement('input');
                input.value = enlace;
                document.body.appendChild(input);
                input.select();
                document.execCommand('copy');
                document.body.removeChild(input);
                mostrarMensaje('✓ ¡Enlace copiado al portapapeles!');
            }});
        }}
        
        function abrirEnlace() {{
            window.open("{url}", '_blank');
        }}
        
        function compartir() {{
            const enlace = "{url}";
            const texto = "🌹 Flores de Amor - ¡Haz clic en las flores y recibe mensajes especiales! 💕";
            
            if (navigator.share) {{
                navigator.share({{
                    title: 'Flores de Amor',
                    text: texto,
                    url: enlace
                }}).catch(err => console.log('Error sharing:', err));
            }} else {{
                // Fallback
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
            }}, 2000);
        }}
        
        // Hacer clicable el enlace
        document.getElementById('enlace').addEventListener('click', function(e) {{
            e.preventDefault();
            window.location.href = "{url}";
        }});
    </script>
</body>
</html>
"""
    
    # Guardar el archivo
    archivo_enlace = Path(__file__).parent / "enlace_movil.html"
    with open(archivo_enlace, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"\n📄 Se creó un archivo: enlace_movil.html")
    print(f"   Abre este archivo en tu navegador para facilitar el acceso desde móvil")

if __name__ == "__main__":
    generar_enlace_compartible()
