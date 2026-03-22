param(
    [switch]$NoWait = $false
)

Write-Host "`n" -ForegroundColor White
Write-Host "=======================================================================" -ForegroundColor Cyan
Write-Host "  FLORES DE AMOR - GENERADOR DE ENLACE PUBLICO MUNDIAL" -ForegroundColor Magenta
Write-Host "=======================================================================" -ForegroundColor Cyan

Write-Host "`n[1] Verificando Ngrok..." -ForegroundColor Yellow

$ngrokCmd = Get-Command ngrok -ErrorAction SilentlyContinue

if (-not $ngrokCmd) {
    Write-Host "[2] Descargando Ngrok..." -ForegroundColor Yellow
    
    try {
        $url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip"
        $zipPath = Join-Path $PSScriptRoot "ngrok.zip"
        
        Write-Host "    Descargando desde: $url" -ForegroundColor Gray
        
        $ProgressPreference = 'SilentlyContinue'
        Invoke-WebRequest -Uri $url -OutFile $zipPath -ErrorAction Stop
        
        Write-Host "    Extrayendo..." -ForegroundColor Gray
        Expand-Archive -Path $zipPath -DestinationPath $PSScriptRoot -Force -ErrorAction Stop
        Remove-Item $zipPath -Force
        
        Write-Host "[OK] Ngrok descargado exitosamente" -ForegroundColor Green
    }
    catch {
        Write-Host "[ERROR] No se pudo descargar Ngrok: $_" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "[OK] Ngrok encontrado en el sistema" -ForegroundColor Green
}

Write-Host "`n=======================================================================" -ForegroundColor Cyan
Write-Host "  INICIANDO NGROK EN PUERTO 8000" -ForegroundColor Cyan
Write-Host "=======================================================================" -ForegroundColor Cyan

Write-Host "`n[3] Iniciando Ngrok..." -ForegroundColor Yellow

try {
    $ngrokPath = Join-Path $PSScriptRoot "ngrok.exe"
    
    if (Test-Path $ngrokPath) {
        $proc = Start-Process -FilePath $ngrokPath -ArgumentList "http", "8000" -PassThru -WindowStyle Normal
    } else {
        $proc = Start-Process -FilePath "ngrok" -ArgumentList "http", "8000" -PassThru -WindowStyle Normal
    }
    
    Write-Host "[OK] Ngrok iniciado" -ForegroundColor Green
    
    Write-Host "`n" -ForegroundColor White
    Write-Host "=======================================================================" -ForegroundColor Cyan
    Write-Host "  ENLACE PUBLICO EN GENERACION" -ForegroundColor Green
    Write-Host "=======================================================================" -ForegroundColor Cyan
    
    Write-Host "`nAbriendo interfaz de Ngrok..." -ForegroundColor Yellow
    Start-Sleep -Seconds 2
    
    Start-Process "http://localhost:4040"
    
    Write-Host "`n📱 En http://localhost:4040 verás tu enlace público" -ForegroundColor Green
    Write-Host "   Ejemplo: https://abc123-456.ngrok-free.app" -ForegroundColor Green
    
    Write-Host "`n" -ForegroundColor White
    Write-Host "=======================================================================" -ForegroundColor Cyan
    Write-Host "  INSTRUCCIONES:" -ForegroundColor Yellow
    Write-Host "=======================================================================" -ForegroundColor Cyan
    
    Write-Host "`n1️⃣  Abre http://localhost:4040 en tu navegador" -ForegroundColor White
    Write-Host "2️⃣  Copia el enlace que aparece (https://...) " -ForegroundColor White
    Write-Host "3️⃣  Comparte por WhatsApp, Email, etc." -ForegroundColor White
    Write-Host "4️⃣  ¡Quien lo reciba accede desde cualquier lugar!" -ForegroundColor White
    
    Write-Host "`n" -ForegroundColor White
    Write-Host "=======================================================================" -ForegroundColor Cyan
    Write-Host "  FUNCIONARÁ MIENTRAS:" -ForegroundColor Yellow
    Write-Host "=======================================================================" -ForegroundColor Cyan
    Write-Host "   ✅ Este script esté abierto" -ForegroundColor Green
    Write-Host "   ✅ Ngrok esté corriendo en su ventana" -ForegroundColor Green
    Write-Host "   ✅ El servidor HTTP esté en puerto 8000" -ForegroundColor Green
    Write-Host "   ✅ Tu PC tenga conexión a internet" -ForegroundColor Green
    
    Write-Host "`n" -ForegroundColor White
    Write-Host "=======================================================================" -ForegroundColor Cyan
    Write-Host "  ENLACE PARA COMPARTIR" -ForegroundColor Magenta
    Write-Host "=======================================================================" -ForegroundColor Cyan
    Write-Host "`nhttps://abc123-456.ngrok-free.app" -ForegroundColor Yellow
    Write-Host "(El enlace exacto aparecerá en http://localhost:4040)" -ForegroundColor Gray
    
    Write-Host "`n" -ForegroundColor White
    Write-Host "=======================================================================" -ForegroundColor Cyan
    Write-Host "  🎁 ¡Tu regalo está listo! 🌹💕✨" -ForegroundColor Magenta
    Write-Host "=======================================================================" -ForegroundColor Cyan
    
    Write-Host "`n" -ForegroundColor White
    
    if (-not $NoWait) {
        Read-Host "Presiona Enter para cerrar"
        $proc.Kill()
    }
}
catch {
    Write-Host "`n[ERROR] $_ " -ForegroundColor Red
    exit 1
}
