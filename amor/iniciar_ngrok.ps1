#!/bin/powershell
# Script para iniciar Ngrok y Flores de Amor

Write-Host "`n=====================================================================" -ForegroundColor Cyan
Write-Host "🌹 FLORES DE AMOR - ENLACE PÚBLICO MUNDIAL 🌹" -ForegroundColor Magenta
Write-Host "=====================================================================" -ForegroundColor Cyan

# Función para obtener la salida de Ngrok
function Get-NgrokURL {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:4040/api/tunnels" -ErrorAction SilentlyContinue
        $data = $response.Content | ConvertFrom-Json
        
        if ($data.tunnels.Count -gt 0) {
            return $data.tunnels[0].public_url
        }
    } catch {
        return $null
    }
}

# Verificar si Ngrok está instalado
Write-Host "`n🔍 Buscando Ngrok..." -ForegroundColor Yellow
$ngrokPath = (Get-Command ngrok -ErrorAction SilentlyContinue).Source

if (-not $ngrokPath) {
    Write-Host "⚠️  Ngrok no está instalado" -ForegroundColor Red
    Write-Host "`n📥 Descargando Ngrok..." -ForegroundColor Yellow
    
    $downloadURL = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip"
    $zipPath = "$PSScriptRoot\ngrok.zip"
    
    try {
        (New-Object Net.WebClient).DownloadFile($downloadURL, $zipPath)
        Write-Host "✅ Descargado" -ForegroundColor Green
        
        Write-Host "📦 Descomprimiendo..." -ForegroundColor Yellow
        Expand-Archive -Path $zipPath -DestinationPath $PSScriptRoot -Force
        Remove-Item $zipPath
        
        Write-Host "✅ Ngrok listo" -ForegroundColor Green
        $ngrokPath = "$PSScriptRoot\ngrok.exe"
    } catch {
        Write-Host "❌ Error descargando Ngrok: $_" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "✅ Ngrok encontrado: $ngrokPath" -ForegroundColor Green
}

# Iniciar Ngrok
Write-Host "`n🚀 Iniciando Ngrok en puerto 8000..." -ForegroundColor Yellow

Start-Process -FilePath $ngrokPath -ArgumentList "http", "8000" -WindowStyle Hidden

# Esperar a que Ngrok se inicie
Start-Sleep -Seconds 3

# Obtener URL pública
$publicURL = Get-NgrokURL

if ($publicURL) {
    Write-Host "`n✅ ¡ENLACE PÚBLICO GENERADO!" -ForegroundColor Green
    Write-Host "`n" 
    Write-Host "╔═════════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
    Write-Host "      🌍 COMPARTE ESTE ENLACE DESDE CUALQUIER LUGAR 🌍" -ForegroundColor Magenta
    Write-Host "╚═════════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
    
    Write-Host "`n📱 ENLACE GLOBAL:" -ForegroundColor Yellow
    Write-Host "   $publicURL" -ForegroundColor Green
    
    Write-Host "`n"
    Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "🎁 INSTRUCCIONES:" -ForegroundColor Yellow
    Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
    
    Write-Host "`n1️⃣  Copia el enlace: $publicURL" -ForegroundColor White
    Write-Host "`n2️⃣  Envía por: WhatsApp, Email, SMS o cualquier red social" -ForegroundColor White
    Write-Host "`n3️⃣  Quien lo reciba: Copia el enlace en el navegador" -ForegroundColor White
    Write-Host "`n4️⃣  ¡Acceso desde cualquier lugar del mundo!" -ForegroundColor White
    
    Write-Host "`n`n════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "✨ CARACTERÍSTICAS:" -ForegroundColor Yellow
    Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "   ✅ Funciona desde otra casa" -ForegroundColor Green
    Write-Host "   ✅ Funciona desde otro país" -ForegroundColor Green
    Write-Host "   ✅ Compatible con iPhone y Android" -ForegroundColor Green
    Write-Host "   ✅ Sin necesidad de VPN" -ForegroundColor Green
    Write-Host "   ✅ Acceso global e ilimitado" -ForegroundColor Green
    
    Write-Host "`n`n════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "💡 IMPORTANTE:" -ForegroundColor Yellow
    Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "   ⚠️  Este script debe mantenerse abierto" -ForegroundColor White
    Write-Host "   ⚠️  El servidor HTTP debe estar corriendo (puerto 8000)" -ForegroundColor White
    Write-Host "   ⚠️  Tu computadora necesita conexión a internet" -ForegroundColor White
    Write-Host "   ⚠️  Presiona Ctrl+C en la ventana de Ngrok para detener" -ForegroundColor White
    
    Write-Host "`n`n════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "✨ ¡Tu regalo está listo para compartir! 🌹💕" -ForegroundColor Magenta
    Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "`n"
    
    # Mantener la ventana abierta
    Write-Host "🟢 Sistema listo. Presiona cualquier tecla para cerrar..." -ForegroundColor Green
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
} else {
    Write-Host "`n❌ No se pudo obtener el enlace público" -ForegroundColor Red
    Write-Host "Asegúrate de que:" -ForegroundColor Yellow
    Write-Host "  • El servidor está corriendo (python -m http.server 8000)" -ForegroundColor White
    Write-Host "  • Ngrok se inició correctamente" -ForegroundColor White
}