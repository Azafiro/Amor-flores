@echo off
REM Script para iniciar Ngrok y exponer Flores de Amor

echo.
echo ======================================================================
echo   FLORES DE AMOR - ENLACE PUBLICO MUNDIAL
echo ======================================================================
echo.

REM Verificar si ngrok está disponible
where ngrok >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo -Descargando Ngrok...
    echo.
    
    REM Descargar ngrok
    powershell -Command "(New-Object Net.WebClient).DownloadFile('https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip', 'ngrok.zip')"
    
    if exist ngrok.zip (
        echo - Descomprimiendo...
        powershell -Command "Expand-Archive -Path ngrok.zip -DestinationPath . -Force"
        del ngrok.zip
        echo [OK] Ngrok descargado
    )
)

echo.
echo - Iniciando Ngrok en puerto 8000...
echo.

start ngrok http 8000

timeout /t 5

echo.
echo ======================================================================
echo   ENLACE PUBLICO GENERADO
echo ======================================================================
echo.
echo Abre http://localhost:4040 para ver el enlace público
echo.
echo INSTRUCCIONES:
echo 1. Copia el enlace que aparece en http://localhost:4040
echo 2. Comparte por WhatsApp, Email, etc.
echo 3. Acceso desde cualquier lugar del mundo!
echo.
echo IMPORTANTE:
echo - El servidor debe estar corriendo (python -m http.server 8000)
echo - Esta ventana debe mantenerse abierta
echo - Presiona Ctrl+C en la ventana de Ngrok para detener
echo.
echo ======================================================================
echo.
pause
