@echo off
REM Flores de Amor - Iniciador del Servidor
REM Este archivo inicia automáticamente el servidor

echo.
echo ============================================================
echo   FLORES DE AMOR - Iniciando Servidor...
echo ============================================================
echo.

REM Verificar si Node.js está disponible
where node >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo [1] Iniciar con Node.js (Recomendado)
    echo [2] Iniciar con Python
    echo.
    set /p choice="Elige una opcion (1 o 2): "
    
    if "%choice%"=="1" (
        echo.
        echo Iniciando servidor Node.js en puerto 8000...
        echo.
        node server.js
        pause
    ) else if "%choice%"=="2" (
        echo.
        echo Iniciando servidor Python en puerto 8000...
        echo.
        python -m http.server 8000
        pause
    ) else (
        cls
        goto :eof
    )
) else (
    echo No se encontró Node.js. Intentando con Python...
    echo.
    python --version >nul 2>nul
    if %ERRORLEVEL% EQU 0 (
        python -m http.server 8000
        pause
    ) else (
        echo.
        echo ERROR: No se encontró Node.js ni Python.
        echo.
        echo Por favor instala uno de estos:
        echo - Node.js: https://nodejs.org/
        echo - Python: https://www.python.org/
        echo.
        pause
        goto :eof
    )
)
