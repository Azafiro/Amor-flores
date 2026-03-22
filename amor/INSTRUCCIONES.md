# 📋 INSTRUCCIONES DE USO DETALLADAS

## Tabla de Contenidos
1. [Instalación](#instalación)
2. [Ejecución](#ejecución)
3. [Uso en Móviles](#uso-en-móviles)
4. [Código QR](#código-qr)
5. [Personalización](#personalización)
6. [Solución de Problemas](#solución-de-problemas)

---

## Instalación

### Requisitos Previos

Necesitas **una** de las siguientes opciones:
- **Python 3.x** (La mayoría de computadoras lo tiene)
- **Node.js 12+**

### Verificar si tienes lo necesario

**Python:**
```bash
python --version
```

**Node.js:**
```bash
node --version
```

Si ves una versión, ¡estás listo!

---

## Ejecución

### 🟢 Opción 1: Windows - La Más Fácil

Simplemente **haz doble clic** en:
```
iniciar_servidor.bat
```

Selecciona tu opción y ¡listo!

### 🔵 Opción 2: Python (Recomendado)

1. Abre **Terminal** o **Cmd**
2. Ve a la carpeta del proyecto
3. Ejecuta:
```bash
python -m http.server 8000
```

Deberías ver:
```
Serving HTTP on 0.0.0.0 port 8000
```

### 🟡 Opción 3: Node.js

1. Abre **Terminal** o **Cmd**
2. Ve a la carpeta del proyecto
3. Ejecuta:
```bash
node server.js
```

Deberías ver:
```
✨ FLORES DE AMOR - SERVIDOR INICIADO
```

### 🔴 Opción 4: Abrir directamente

Simplemente abre `index.html` con tu navegador (sin servidor).

---

## Uso

### En tu Computadora

1. Abre tu navegador web
2. Ve a: `http://localhost:8000`
3. ¡Disfruta! 🌹

### Interacción

- **Haz clic** en cualquier flor
- **Aparecerá** un mensaje especial
- **Cierra** el mensaje haciendo clic en ✕
- **Reinicia** haciendo clic en 🔄 Reiniciar

---

## Uso en Móviles

### Paso 1: Obtener tu IP Local

**Windows:**
```bash
ipconfig
```
Busca "IPv4 Address" (ej: 192.168.1.100)

**Mac/Linux:**
```bash
ifconfig
```
Busca "inet" (ej: 192.168.1.100)

### Paso 2: Asegúrate que el servidor está corriendo
Deberías tener una terminal con el servidor activo.

### Paso 3: En tu Móvil

En el navegador del móvil, escribe:
```
http://TU-IP-LOCAL:8000
```

Ejemplo:
```
http://192.168.1.100:8000
```

---

## Código QR

### Crear un Código QR

**Opción 1: Con el script Python**
```bash
python generar_qr.py
```

Sigue las instrucciones y se créará `codigo_qr.png`

**Opción 2: Online**
1. Ve a: https://www.qr-code-generator.com/
2. Pega tu URL: `http://192.168.1.100:8000`
3. Descarga el código QR

### Compartir

- Imprime el código QR
- Envíalo por WhatsApp, Email, etc.
- Otros pueden escanear y acceder a la app

---

## Personalización

### Cambiar Mensajes

Abre `config.json`:

```json
"messages": [
  "Tu mensaje 1",
  "Tu mensaje 2",
  "Tu mensaje 3",
  "Tu mensaje 4",
  "Tu mensaje 5"
]
```

Asegúrate de tener exactamente 5 mensajes.

### Cambiar Flores

Abre `config.json`:

```json
"flowers": [
  "🌹",
  "🌺",
  "🌸",
  "🌼",
  "💐"
]
```

Puedes usar cualquier emoji.

### Cambiar Título

Abre `config.json`:

```json
"title": "Tu Título",
"subtitle": "Tu Subtítulo"
```

### Cambiar Colores

Abre `config.json`:

```json
"colors": {
  "primary": "#667eea",
  "secondary": "#764ba2",
  "messageText": "#764ba2"
}
```

Usa códigos de color hexadecimal.

---

## Solución de Problemas

### "Puerto 8000 ya está en uso"

**Solución:**
```bash
python -m http.server 8001
```

O cambia a otro puerto diferente (8001, 8002, etc.)

### No puedo acceder desde el móvil

**Verifica:**
1. ¿El servidor está corriendo?
2. ¿Tu móvil está en la misma red WiFi?
3. ¿La IP es correcta?
4. ¿El firewall está bloqueando?

**Intenta:**
- Desactiva el firewall temporalmente
- Reinicia el router WiFi
- Intenta con otro smartphone

### El diseño se ve extraño

**Soluciones:**
- Recarga la página (Ctrl+R o Cmd+R)
- Borra el caché del navegador
- Intenta otro navegador
- Asegúrate que el navegador tiene JavaScript habilitado

### No veo los mensajes

**Verifica:**
- `config.json` tiene 5 mensajes
- No hay caracteres especiales que causen problemas
- Abre la consola (F12) para ver si hay errores

---

## Consejos Útiles

✨ El servidor puede estar corriendo en segundo plano toda la noche.

✨ Abre la aplicación en varias pestañas sin problema.

✨ Puedes compartir el enlace con múltiples personas simultáneamente.

✨ La aplicación funciona sin internet una vez cargada.

✨ Personaliza los mensajes para que sean especiales.

---

## Contacto y Soporte

Para más ayuda:
1. Abre la **Consola del Navegador** (F12)
2. Revisa si hay errores
3. Consulta el archivo README.md

---

**¡Disfruta compartiendo amor con flores! 🌹💕✨**
