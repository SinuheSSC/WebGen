# 📝 Compilador WebGen con ANTLR

## ¿Qué es ANTLR?

**ANTLR** (Another Language Recognition Tool) es un potente generador de compiladores que automatiza la creación de lexers y parsers a partir de una gramática formal.

## Ventajas de usar ANTLR

- ✅ **Mantenimiento automático**: Cambios en la gramática → Cambios en el lexer/parser
- ✅ **Robustez**: Manejo formal de errores y recuperación
- ✅ **Escalabilidad**: Fácil agregar nuevos comandos sin modificar el compilador
- ✅ **Compatibilidad**: Funciona en Java, Python, C#, JavaScript, Go, etc.
- ✅ **AST formal**: Árbol de sintaxis abstracta (Abstract Syntax Tree)

---

## Archivos generados por ANTLR

### 1. **WebGen.g4** (Gramática)
Ubicación: `c:\LenguAuto\PROYECTOU2\WebGen.g4`

Define las **reglas léxicas y sintácticas** del lenguaje WebGen:

```antlr
// Punto de entrada
programa: comando+ EOF;

// Ejemplos de comandos
comandoPagina: 'pagina' IDENTIFICADOR;
comandoTitulo: 'titulo' STRING;
comandoOpcion: 'opcion' STRING 'enlace' STRING;

// Tokens
IDENTIFICADOR: [a-zA-Z_][a-zA-Z0-9_]*;
STRING: '"' (~["\\\r\n] | '\\' .)* '"';
```

### 2. **WebGenLexer.py** (Analizador Léxico)
Generado automáticamente por ANTLR.

- Convierte el código fuente en **tokens** (palabras clave, identificadores, strings, etc.)
- Salta espacios en blanco y comentarios
- Ejemplo: `pagina MiSitio` → `[PAGINA, IDENTIFICADOR("MiSitio")]`

### 3. **WebGenParser.py** (Analizador Sintáctico)
Generado automáticamente por ANTLR.

- Verifica que los tokens sigan la estructura definida en la gramática
- Crea un **Árbol de Sintaxis Abstracta (AST)**
- Detecta errores sintácticos automáticamente

### 4. **WebGenVisitor.py** (Visitor Pattern)
Generado automáticamente por ANTLR.

- Proporciona métodos para "visitar" cada nodo del AST
- Permite definir acciones para cada tipo de comando
- Ejemplo: `visitComandoTitulo()`, `visitComandoMenu()`, etc.

---

## Compilador ANTLR: `compilador_antlr.py`

Ubicación: `c:\LenguAuto\PROYECTOU2\compilador_antlr.py`

### Flujo de compilación:

```
1. InputStream(codigo)           → Entrada de texto
2. WebGenLexer                   → Tokenización
3. CommonTokenStream             → Flujo de tokens
4. WebGenParser                  → Análisis sintáctico → AST
5. CompiladoWebGenANTLR.visit()  → Generación de HTML
6. resultado JSON                → Respuesta
```

### Ejemplo de uso:

```python
from compilador_antlr import compilar_con_antlr

codigo = """
pagina MiSitio
titulo "Bienvenido"
texto "Hola mundo"
fin pagina
"""

resultado = compilar_con_antlr(codigo)
print(resultado["html"])  # Página HTML generada
```

---

## Integración en el servidor

### Cambio en `servidor_universal.py`:

```python
# Importar el compilador ANTLR
from compilador_antlr import compilar_con_antlr

# En do_POST():
resultado = compilar_con_antlr(codigo)  # Compilar con ANTLR

# FALLBACK a compilador original si ANTLR falla:
if not resultado.get("exito", True):
    compilador = CompiladorUniversal()
    resultado = compilador.compilar(codigo)
```

**Ventaja**: Si ANTLR genera un error, el servidor automáticamente usa el compilador original como fallback.

---

## Cómo regenerar los archivos ANTLR

Si modificas la gramática `WebGen.g4`, ejecuta:

```bash
java -jar antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor -no-listener WebGen.g4
```

Esto regenera:
- `WebGenLexer.py`
- `WebGenParser.py`
- `WebGenVisitor.py`

---

## Extender la gramática

### Ejemplo: Agregar comando `color`

1. **Modificar `WebGen.g4`**:
```antlr
comandoColor: 'color' IDENTIFICADOR STRING;
```

2. **Agregar al parser**:
```antlr
comando
    : comandoPagina
    | ...
    | comandoColor
    ;
```

3. **Regenerar**:
```bash
java -jar antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor WebGen.g4
```

4. **Implementar en `compilador_antlr.py`**:
```python
def visitComandoColor(self, ctx):
    id_elemento = ctx.IDENTIFICADOR().getText()
    color = ctx.STRING().getText()[1:-1]
    # ... aplicar estilo
```

---

## Ventajas sobre regex (validación original)

| Aspecto | Regex | ANTLR |
|--------|-------|-------|
| **Mantenibilidad** | Difícil, muchas líneas | Gramática clara |
| **Extensibilidad** | Agregar comando = editar regex | Agregar comando = editar gramática |
| **Errores** | Básicos | Detallados y formales |
| **AST** | No | Sí, estructura completa |
| **Recuperación de errores** | No | Sí, automática |
| **Documentación** | Implícita | Explícita en .g4 |

---

## Archivos del proyecto

```
c:\LenguAuto\PROYECTOU2\
├── WebGen.g4                     ← Gramática (fuente)
├── WebGenLexer.py                ← Lexer generado (no editar)
├── WebGenParser.py               ← Parser generado (no editar)
├── WebGenVisitor.py              ← Visitor base generado (no editar)
├── compilador_antlr.py           ← Compilador que usa ANTLR (editar este)
├── servidor_universal.py         ← Servidor que usa ANTLR como primario
├── compilador_basico.py          ← Compilador original (fallback)
├── ide_profesional.html          ← IDE frontend
├── README_COMANDOS.md            ← Referencia de comandos
├── VALIDACION_LEXICA.md          ← Validación con regex
└── antlr-4.13.1-complete.jar     ← Compilador ANTLR (binario)
```

---

## Resumen

✅ **ANTLR genera automáticamente** lexer, parser y visitor  
✅ **Compilador WebGen** usa ANTLR para análisis robusto  
✅ **Gramática clara** facilita mantener el lenguaje  
✅ **Servidor integrado** usa ANTLR como primario con fallback  
✅ **Extensible**: Agregar comandos es cuestión de editar la gramática  

**Resultado**: Un compilador profesional, mantenible y fácil de extender.
