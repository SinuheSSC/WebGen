# 🚀 WebGen ANTLR v2.0 - Guía de Inicio Rápido

## ⚡ Inicio Rápido (3 pasos)

### 1️⃣ Inicializar el proyecto
```powershell
.\INICIAR.ps1
```
Esto verifica/crea virtual environment, instala dependencias y genera archivos ANTLR si es necesario.

### 2️⃣ Iniciar el servidor
```powershell
.\SERVIDOR.ps1
```
O directamente:
```bash
python servidor_universal.py
```

### 3️⃣ Abrir en navegador
```
http://localhost:8000
```

---

## 📋 Estructura del Proyecto

```
c:\LenguAuto\PROYECTOU2\
│
├── 🚀 SCRIPTS DE INICIO
│   ├── INICIAR.ps1                 ← Inicializa todo (ejecuta PRIMERO)
│   └── SERVIDOR.ps1                ← Inicia servidor (ejecuta SEGUNDO)
│
├── 🔧 COMPILADORES
│   ├── servidor_universal.py       ← Servidor HTTP principal
│   ├── compilador_antlr.py         ← Compilador ANTLR (primario)
│   └── compilador_basico.py        ← Compilador Regex (fallback)
│
├── 📝 GRAMÁTICA ANTLR
│   ├── WebGen.g4                   ← Gramática formal
│   ├── WebGenLexer.py              ← Lexer generado por ANTLR
│   ├── WebGenParser.py             ← Parser generado por ANTLR
│   └── WebGenVisitor.py            ← Visitor generado por ANTLR
│
├── 🎨 INTERFAZ
│   ├── ide_profesional.html        ← IDE web con editor y preview
│   └── pagina_generada.html        ← Página generada (se actualiza)
│
├── 📚 DOCUMENTACIÓN
│   ├── README_COMANDOS.md          ← Referencia de comandos
│   ├── VALIDACION_LEXICA.md        ← Validación con Regex
│   ├── ANTLR_COMPILADOR.md         ← Explicación de ANTLR
│   ├── IMPLEMENTACION_ANTLR.md     ← Resumen de implementación
│   ├── INICIO_RAPIDO.md            ← Este archivo
│   └── QUIZ_ANTLR.md               ← Preguntas para profesor
│
├── 📊 DATOS CRUD
│   ├── crud_spec.json              ← Especificación CRUD
│   └── crud_specification.json     ← Especificación alternativa
│
└── 🛠️ HERRAMIENTAS
    ├── antlr-4.13.1-complete.jar   ← Compilador ANTLR
    └── .venv/                       ← Virtual environment Python
```

---

## 🎯 Flujo de Trabajo

```
CÓDIGO WEBGEN (en IDE)
        ↓
    POST /compilar
        ↓
COMPILADOR ANTLR
        ↓
    [Si falla → FALLBACK Regex]
        ↓
HTML + CRUD + ERRORES
        ↓
    JSON Response
        ↓
IDE actualiza preview
```

---

## 📌 Comandos Disponibles

Ver `README_COMANDOS.md` para la lista completa.

**Estructura básica**:
```
pagina MiSitio
titulo "Mi Página"
texto "Contenido"
fin pagina
```

**Con menú**:
```
pagina MiSitio
menu
opcion "Inicio" enlace "index.html"
opcion "Contacto" enlace "contact.html"

titulo "Bienvenido"
texto "Mi contenido"
fin pagina
```

**Con CRUD**:
```
pagina MiSitio
base_datos usuarios
tabla Personas
campo nombre
campo email
campo telefono

titulo "Sistema de Usuarios"
fin pagina
```

---

## 🔧 Troubleshooting

### Error: "Python no encontrado"
```powershell
# Verifica que Python esté instalado
python --version

# O usa el path completo
C:\Users\TuUsuario\AppData\Local\Programs\Python\Python313\python.exe servidor_universal.py
```

### Error: "Virtual environment no encontrado"
```powershell
# Crea uno manualmente
python -m venv .venv

# Activa
.\.venv\Scripts\Activate.ps1

# Instala dependencias
pip install antlr4-python3-runtime
```

### Error: "ANTLR no encontrado"
```powershell
# Ejecuta el inicializador
.\INICIAR.ps1
```

### Error: "Puerto 8000 ya en uso"
```powershell
# Encuentra qué usa el puerto
netstat -ano | findstr :8000

# Usa otro puerto editando servidor_universal.py
# Cambia: httpd = HTTPServer(('localhost', 8000), ...)
# Por:    httpd = HTTPServer(('localhost', 8001), ...)
```

### Error al visitar http://localhost:8000
1. Verifica que el servidor esté corriendo (debería ver el banner)
2. Si ves "Connection refused", el servidor no inició
3. Revisa si hay errores en la consola
4. Intenta con `python -u servidor_universal.py` para ver output

---

## 🧪 Pruebas Rápidas

### Test 1: Compilador ANTLR directo
```powershell
python compilador_antlr.py
# Debe crear pagina_antlr.html
```

### Test 2: Servidor + IDE
```powershell
.\SERVIDOR.ps1
# Luego abre http://localhost:8000
# Escribe código en el editor y compila
```

### Test 3: Envío POST directo
```powershell
$codigo = @"
pagina Test
titulo "Prueba"
fin pagina
"@

Invoke-WebRequest -Uri "http://localhost:8000/compilar" `
                  -Method POST `
                  -Body $codigo `
                  -ContentType "text/plain" | Select-Object -ExpandProperty Content
```

---

## 📚 Documentación Completa

- **README_COMANDOS.md**: Sintaxis y ejemplos de todos los comandos
- **VALIDACION_LEXICA.md**: Cómo funciona la validación con Regex
- **ANTLR_COMPILADOR.md**: Detalles técnicos de ANTLR
- **IMPLEMENTACION_ANTLR.md**: Arquitectura y decisiones de diseño
- **QUIZ_ANTLR.md**: Preguntas para explicar al profesor

---

## 🎓 Para tu Presentación

**Orden de demostración**:

1. **Mostrar gramática**: `WebGen.g4` (definición formal)
2. **Mostrar archivos generados**: `WebGenLexer.py`, `WebGenParser.py`, `WebGenVisitor.py`
3. **Compilador**: `compilador_antlr.py` (implementación)
4. **Demo en vivo**: Abrir IDE y compilar código
5. **Comparación**: Regex vs ANTLR (ventajas)

**Qué contar**:
> "WebGen es un DSL que genera HTML. Implementé un compilador profesional usando ANTLR, que es el estándar industrial para crear lenguajes. La gramática formal define todos los comandos, y ANTLR automáticamente genera el lexer y parser. Esto demuestra comprensión de compiladores, parsing y arquitectura de software."

---

## ✅ Checklist de Inicio

- [ ] Ejecutar `.\INICIAR.ps1`
- [ ] Ejecutar `.\SERVIDOR.ps1`
- [ ] Abrir http://localhost:8000
- [ ] Escribir código en el editor
- [ ] Ver preview HTML en tiempo real
- [ ] Probar con código inválido (ver errores)
- [ ] Descargar HTML generado
- [ ] Verificar archivo `pagina_generada.html`

---

**Estado**: ✅ Sistema completamente funcional  
**Tecnología**: Python + ANTLR + HTML/JS  
**Versión**: 2.0 (ANTLR)  
**Fecha**: 3 de Diciembre de 2025
