@echo off
echo ========================================
echo   Clasificador de Gatos y Perros
echo ========================================
echo.

echo [1/3] Verificando configuracion...
python test_setup.py
if %errorlevel% neq 0 (
    echo.
    echo ERROR: La configuracion no es correcta
    pause
    exit /b 1
)

echo.
echo [2/3] Iniciando Backend...
start "Backend - Flask API" cmd /k "python backend_run.py"

timeout /t 3 /nobreak >nul

echo [3/3] Iniciando Frontend...
start "Frontend - Web UI" cmd /k "python frontend_run.py"

timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo   Aplicacion iniciada correctamente!
echo ========================================
echo.
echo Backend:  http://localhost:5000/api
echo Frontend: http://localhost:3000
echo.
echo Abriendo navegador...
timeout /t 2 /nobreak >nul
start http://localhost:3000

echo.
echo Presiona cualquier tecla para cerrar esta ventana
echo (Los servidores seguiran corriendo en sus ventanas)
pause >nul
