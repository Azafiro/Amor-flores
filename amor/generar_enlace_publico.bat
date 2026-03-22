@echo off
REM Flores de Amor - Crear Enlace Público

echo.
echo =========================================================================
echo  FLORES DE AMOR - GENERADOR DE ENLACE PUBLICO
echo =========================================================================
echo.

echo [1] Verificando si Ngrok está instalado...

where ngrok >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [2] Descargando Ngrok... (esto puede tomar un momento)
    
    powershell -NoProfile -Command ^
        "$ProgressPreference='SilentlyContinue'; ^
         $url='https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip'; ^
         Invoke-WebRequest -Uri $url -OutFile ngrok.zip; ^
         Expand-Archive -Path ngrok.zip -DestinationPath . -Force; ^
         Remove-Item ngrok.zip"
    
    if exist ngrok.exe (
        echo [OK] Ngrok descargado exitosamente
    ) else (
        echo [ERROR] No se pudo descargar Ngrok
        pause
        exit /b 1
    )
) else (
    echo [OK] Ngrok encontrado en el sistema
)

echo.
echo [3] Asegurando que el servidor HTTP esté corriendo en puerto 8000...
echo.

REM Iniciar Ngrok
echo =========================================================================
echo  INICIANDO NGROK...
echo =========================================================================
echo.

echo Abre una nueva ventana del navegador en: http://localhost:4040
echo Allí verás tu enlace publico.
echo.
echo El enlace será algo como:
echo   https://abc123-456.ngrok-free.app
echo.
echo Para detener, cierra esta ventana.
echo.
echo =========================================================================
echo.

start ngrok http 8000
timeout /t 5

powershell -Command "Start-Process 'http://localhost:4040'"

pause
