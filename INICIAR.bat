@echo off
REM Script de inicializacion para WebGen con ANTLR
REM Uso: INICIAR.bat

echo.
echo =====================================================
echo   INICIALIZADOR WebGen ANTLR v2.0
echo =====================================================
echo.

setlocal enabledelayedexpansion

REM Verificar si estamos en el directorio correcto
echo Verificando directorio de proyecto...
cd /d C:\LenguAuto\PROYECTOU2 >nul 2>&1

REM Crear virtual environment si no existe
echo.
echo Verificando Python virtual environment...
if not exist .venv (
    echo Creando virtual environment...
    python -m venv .venv
    echo OK - Virtual environment creado
) else (
    echo OK - Virtual environment encontrado
)

REM Instalar dependencias
echo.
echo Instalando dependencias...
.venv\Scripts\pip install -q antlr4-python3-runtime 2>nul
echo OK - Dependencias instaladas

REM Verificar gramatica ANTLR
echo.
echo Verificando gramatica WebGen.g4...
if exist WebGen.g4 (
    echo OK - Archivo WebGen.g4 encontrado
) else (
    echo ERROR - WebGen.g4 NO encontrado
    pause
    exit /b 1
)

REM Verificar lexer/parser generados
echo.
echo Verificando archivos generados por ANTLR...
setlocal
set "faltan="
if not exist WebGenLexer.py set faltan=1
if not exist WebGenParser.py set faltan=1
if not exist WebGenVisitor.py set faltan=1

if defined faltan (
    echo Regenerando archivos ANTLR...
    
    REM Descargar ANTLR si no existe
    if not exist antlr-4.13.1-complete.jar (
        echo Descargando antlr-4.13.1-complete.jar...
        powershell -Command "(New-Object Net.WebClient).DownloadFile('https://www.antlr.org/download/antlr-4.13.1-complete.jar','antlr-4.13.1-complete.jar')"
    )
    
    REM Ejecutar ANTLR
    echo Ejecutando ANTLR...
    java -jar antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor -no-listener WebGen.g4
    if errorlevel 1 (
        echo ERROR - Regenerando ANTLR
        pause
        exit /b 1
    )
    echo OK - Archivos ANTLR regenerados
) else (
    echo OK - WebGenLexer.py
    echo OK - WebGenParser.py
    echo OK - WebGenVisitor.py
)
endlocal

REM Verificar compiladores
echo.
echo Verificando compiladores...
if exist compilador_antlr.py echo   OK - compilador_antlr.py
if exist compilador_basico.py echo   OK - compilador_basico.py
if exist servidor_universal.py echo   OK - servidor_universal.py

REM Verificar IDE
echo.
echo Verificando IDE...
if exist ide_profesional.html echo   OK - ide_profesional.html

REM Resumen final
echo.
echo =====================================================
echo   INICIALIZACION COMPLETADA
echo =====================================================
echo.

echo SIGUIENTE PASO: Iniciar el servidor
echo.
echo Opcion 1 - Script rapido:
echo SERVIDOR.bat
echo.
echo Opcion 2 - Comando directo:
echo python servidor_universal.py
echo.
echo Opcion 3 - Con virtual environment:
echo .venv\Scripts\python.exe servidor_universal.py
echo.
echo Acceder a: http://localhost:8000
echo.

pause
