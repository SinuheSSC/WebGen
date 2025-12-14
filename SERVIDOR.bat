@echo off
REM Script para iniciar el servidor WebGen
REM Uso: SERVIDOR.bat

echo.
echo =========================================================
echo   SERVIDOR WEBGEN UNIVERSAL - COMPILADOR ANTLR v2.0
echo =========================================================
echo.

REM Verificar que el virtual environment exista
if not exist .venv\Scripts\python.exe (
    echo ERROR - Virtual environment no encontrado
    echo.
    echo Primero ejecuta: INICIAR.bat
    pause
    exit /b 1
)

REM Informacion del servidor
echo INFORMACION DEL SERVIDOR:
echo.
echo   URL:        http://localhost:8000
echo   Compilador: ANTLR + Fallback Regex
echo   Acepta:     JSON, Form-data, Texto plano
echo   Debug:      ACTIVADO
echo.

REM Iniciar servidor
echo Iniciando servidor...
echo.

.venv\Scripts\python.exe servidor_universal.py

echo.
echo Servidor detenido
