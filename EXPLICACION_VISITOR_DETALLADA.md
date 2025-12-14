# 🔬 EXPLICACIÓN DETALLADA DEL VISITOR PATTERN EN ANTLR

## 📌 ¿QUÉ ES EL VISITOR PATTERN?

El **visitor pattern** es un patrón de diseño que permite **recorrer una estructura de árbol** (AST) y ejecutar acciones específicas en cada nodo sin modificar la estructura del árbol mismo.

**Analogía del mundo real:**
- El AST es como un **edificio** (estructura compleja)
- El visitor es como un **inspector** que camina por cada habitación
- Cada método `visitComando*` es la **acción** que realiza en esa habitación
- El inspector recolecta información o realiza cambios (generar HTML, recolectar datos, registrar errores)

---

## 🏗️ ARQUITECTURA: CÓMO FUNCIONA EL VISITOR

```
CÓDIGO DEL USUARIO
    ↓
LEXER (WebGenLexer.py)
    • Convierte texto en tokens
    • Ejemplo: "titulo "Hola"" → [TOKEN_TITULO, STRING("Hola")]
    ↓
PARSER (WebGenParser.py)
    • Verifica estructura contra gramática
    • Construye AST (árbol sintáctico)
    ↓
AST (Árbol de Sintaxis Abstracta)
    programa
    ├── comando
    │   └── comandoTitulo
    │       └── STRING: "Hola"
    └── comando
        └── comandoFinPagina
    ↓
VISITOR (CompiladoWebGenANTLR)
    • Recorre el AST nodo por nodo
    • Por cada nodo, ejecuta visitComando*
    • Transforma AST en HTML
    ↓
HTML + CRUD DATA + ERRORES
```

---

## 🎯 ESTRUCTURA DE LA CLASE VISITOR

### 1. **Clase que hereda de WebGenVisitor**

```python
class CompiladoWebGenANTLR(WebGenVisitor):
    """Visitor que genera HTML a partir del AST de ANTLR"""
```

**¿Qué es WebGenVisitor?**
- Clase base generada por ANTLR
- Define métodos vacíos: `visitPrograma()`, `visitComandoPagina()`, `visitComandoTitulo()`, etc.
- Tu clase extiende esto e implementa la lógica

**¿De dónde viene WebGenVisitor?**
```bash
# ANTLR genera WebGenVisitor.py cuando ejecutas:
java -jar antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor WebGen.g4
```

---

### 2. **Estado del Visitor (variables de instancia)**

```python
def __init__(self):
    self.html = ""                                    # Acumula HTML final
    self.crud_data = {"database": "", "table": "", "fields": []}  # Datos CRUD
    self.errores = []                                 # Lista de errores
    self.en_menu = False                              # Flag: ¿estamos en un menu?
    self.en_seccion = False                           # Flag: ¿estamos en una seccion?
    self.en_crud = False                              # Flag: ¿estamos en CRUD?
```

**Por qué los flags (en_menu, en_seccion, etc.)?**
- El visitor recorre el árbol en orden (preorder)
- No puede "ver hacia atrás" fácilmente
- Los flags permiten validación semántica (contexto)
- Ejemplo: si ves `opcion`, ¿está dentro de `menu`? Revisa `en_menu`

---

## 🔄 FLUJO DE EJECUCIÓN PASO A PASO

### **Fase 1: visitPrograma (punto de entrada)**

```python
def visitPrograma(self, ctx):
    """Punto de entrada: procesa todos los comandos"""
    print("🚀 COMPILANDO CON ANTLR...")
    
    # PASO 1: Crear template HTML base
    self.html = """<!DOCTYPE html>
<html>
<head>
    <title>Sistema WebGen</title>
    <style>
        [... 40+ líneas CSS ...]
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Sistema WebGen</h1>
        </div>
"""
    
    # PASO 2: Visitar todos los comandos hijos
    self.visitChildren(ctx)
    # ← Esto es crucial: recorre cada hijo del nodo programa
    # ← Para cada hijo, llama al visitComando* correspondiente
    # ← Los resultados se concatenan en self.html
    
    # PASO 3: Cerrar etiquetas abiertas
    if self.en_menu:
        self.html += '</div>'
    if self.en_seccion:
        self.html += '</div>'
    if self.en_crud:
        self.html += '</div></div>'
    
    # PASO 4: Cerrar estructura HTML
    self.html += """
    </div>
</body>
</html>"""
    
    # PASO 5: Retornar resultado
    return {
        "html": self.html,           # HTML final completo
        "crud": self.crud_data,      # Datos recolectados
        "errores": self.errores,     # Errores encontrados
        "exito": len(self.errores) == 0  # ¿Se compiló sin errores?
    }
```

**Lo más importante: `self.visitChildren(ctx)`**
```python
self.visitChildren(ctx)
```
Esto es lo que hace que el visitor recorra todo el árbol.

Pseudocódigo de visitChildren:
```python
def visitChildren(self, ctx):
    for i in range(ctx.getChildCount()):
        child = ctx.getChild(i)
        # MAGIA AQUI: llama al método visit* correspondiente
        # Si child es comandoPagina, llama visitComandoPagina()
        # Si child es comandoTitulo, llama visitComandoTitulo()
        # etc.
        self.visit(child)  # Esto es polimorfismo
```

---

### **Fase 2: Visitación de Comandos**

El visitor recorre el árbol. Para cada nodo comando, ejecuta el método `visitComando*` correspondiente.

**Ejemplo 1: visitComandoTitulo**

```python
def visitComandoTitulo(self, ctx):
    # ENTRADA: ctx = nodo AST del comando
    # Estructura del nodo (según gramática WebGen.g4):
    #   comandoTitulo: 'titulo' STRING;
    #                   ↑
    #                   palabra clave literal
    #                          ↑
    #                          este es lo que extraemos
    
    # PASO 1: Extraer parámetro
    titulo = ctx.STRING().getText()[1:-1]
    # ctx.STRING() → retorna el token STRING del nodo
    # .getText() → obtiene el texto con comillas: '"Hola"'
    # [1:-1] → quita primera y última comilla: "Hola" → Hola
    
    # PASO 2: Generar HTML
    self.html += f'<h2 style="color: #333; border-bottom: 2px solid #667eea; padding-bottom: 10px;">{titulo}</h2>'
    # Concatena a self.html la etiqueta <h2> con el título
    
    # PASO 3: Log (para debugging)
    print(f"✅ Título: {titulo}")
```

**Entrada:**
```
AST nodo: comandoTitulo
          └── STRING: '"Bienvenido"'
```

**Salida:**
```
self.html += '<h2 style="...">Bienvenido</h2>'
# Ahora self.html contiene esa etiqueta
```

---

**Ejemplo 2: visitComandoBoton (con 2 parámetros)**

```python
def visitComandoBoton(self, ctx):
    # ENTRADA: ctx = nodo AST del comando
    # Estructura del nodo (según gramática):
    #   comandoBoton: 'boton' STRING 'enlace' STRING;
    #                          ↑                    ↑
    #                   STRING 1              STRING 2
    
    # Usuario escribe: boton "Enviar" enlace "enviar.html"
    
    # PASO 1: Extraer parámetros
    strings = ctx.STRING()  # Retorna lista con los 2 STRINGs
    # strings[0] = STRING: '"Enviar"'
    # strings[1] = STRING: '"enviar.html"'
    
    texto = strings[0].getText()[1:-1]      # "Enviar"
    enlace = strings[1].getText()[1:-1]     # "enviar.html"
    
    # PASO 2: Generar HTML
    self.html += f'<a href="{enlace}" class="boton">{texto}</a>'
    # Concatena: <a href="enviar.html" class="boton">Enviar</a>
    
    # PASO 3: Log
    print(f"✅ Botón: {texto}")
```

**Entrada del usuario:**
```
boton "Enviar" enlace "enviar.html"
       ↑ string[0]          ↑ string[1]
```

**AST generado:**
```
comandoBoton
├── 'boton'
├── STRING: '"Enviar"'
├── 'enlace'
└── STRING: '"enviar.html"'
```

**HTML generado:**
```html
<a href="enviar.html" class="boton">Enviar</a>
```

---

**Ejemplo 3: visitComandoOpcion (con validación semántica)**

```python
def visitComandoOpcion(self, ctx):
    # PASO 1: Validación semántica
    if not self.en_menu:
        # El usuario escribió 'opcion' pero no estamos en un 'menu'
        # Esto es un ERROR SEMANTICO (sintaxis válida, pero contexto inválido)
        self.errores.append({
            "linea": ctx.getSourceInterval().start,
            "error": "El comando 'opcion' debe estar dentro de un bloque 'menu'"
        })
        return  # No procesamos, salimos
    
    # PASO 2: Extraer parámetros
    strings = ctx.STRING()
    texto = strings[0].getText()[1:-1]
    enlace = strings[1].getText()[1:-1]
    
    # PASO 3: Generar HTML
    self.html += f'<a href="{enlace}">{texto}</a>'
    print(f"✅ Opción: {texto}")
```

**¿Cómo sabe que estamos en un menu?**
- Cuando `visitComandoMenu()` se ejecuta, establece `self.en_menu = True`
- Luego, cuando se visita un `opcion`, revisa el flag
- Cuando se cierra el menu o comienza una sección, establece `self.en_menu = False`

**Ejemplo de validación:**

✅ **VÁLIDO:**
```
menu
opcion "Inicio" enlace "index.html"
opcion "Contacto" enlace "contact.html"
```
- visitComandoMenu() → self.en_menu = True
- visitComandoOpcion() → self.en_menu es True → ✅ procesa
- visitComandoOpcion() → self.en_menu es True → ✅ procesa

❌ **INVÁLIDO:**
```
opcion "Inicio" enlace "index.html"
menu
```
- visitComandoOpcion() → self.en_menu es False → ❌ error
- visitComandoMenu() → self.en_menu = True

---

### **Fase 3: Métodos Simples**

**visitComandoPagina:**
```python
def visitComandoPagina(self, ctx):
    nombre = ctx.IDENTIFICADOR().getText()
    # Extrae el identificador de la regla: 'pagina' IDENTIFICADOR
    # Usuario escribió: pagina MiSitio
    # nombre = "MiSitio"
    
    # Reemplaza el título del template
    self.html = self.html.replace('Sistema WebGen', nombre)
    # Cambia <h1>Sistema WebGen</h1> → <h1>MiSitio</h1>
    
    print(f"✅ Página: {nombre}")
```

**visitComandoTexto:**
```python
def visitComandoTexto(self, ctx):
    texto = ctx.STRING().getText()[1:-1]
    # Extrae el STRING
    
    self.html += f'<p class="texto">{texto}</p>'
    # Agrega párrafo
    
    print(f"✅ Texto: {texto}")
```

**visitComandoLista:**
```python
def visitComandoLista(self, ctx):
    items_str = ctx.STRING().getText()[1:-1]
    # Extrae: "item1,item2,item3"
    
    items = [item.strip() for item in items_str.split(',')]
    # Divide por coma y quita espacios
    # ["item1", "item2", "item3"]
    
    self.html += '<ul class="lista-webgen">'
    for item in items:
        self.html += f'<li>{item}</li>'
    self.html += '</ul>'
    # Genera: <ul><li>item1</li><li>item2</li>...</ul>
    
    print(f"✅ Lista con {len(items)} items")
```

---

### **Fase 4: Métodos CRUD**

```python
def visitComandoBaseDatos(self, ctx):
    db = ctx.IDENTIFICADOR().getText()
    
    # Almacena en self.crud_data
    self.crud_data["database"] = db
    
    # Genera HTML
    self.html += f'<div class="crud-info"><h4>🗃️ BASE DE DATOS: {db}</h4>'
    
    # Activa flag para validación
    self.en_crud = True
    
    print(f"✅ BD: {db}")

def visitComandoTabla(self, ctx):
    tabla = ctx.IDENTIFICADOR().getText()
    self.crud_data["table"] = tabla
    self.html += f'<p><strong>📋 Tabla:</strong> {tabla}</p><div style="margin-top: 10px;">'
    print(f"✅ Tabla: {tabla}")

def visitComandoCampo(self, ctx):
    campo = ctx.IDENTIFICADOR().getText()
    
    # Agregar a lista de campos
    self.crud_data["fields"].append(campo)
    
    # Generar HTML para mostrar el campo
    self.html += f'<span class="campo">📌 {campo}</span>'
    
    print(f"✅ Campo: {campo}")
```

**Resultado final en self.crud_data:**
```python
{
    "database": "Empresa",
    "table": "Productos",
    "fields": ["Nombre", "Precio", "Clave"]
}
```

---

## 🎬 EJEMPLO COMPLETO: ENTRADA → SALIDA

### **ENTRADA (lo que el usuario escribe):**
```
pagina MiSitio
titulo "Bienvenido"
texto "Este es mi sitio"
boton "Enviar" enlace "enviar.html"
fin pagina
```

### **PASO 1: LEXER**
```
TOKEN_PAGINA
IDENTIFICADOR("MiSitio")
TOKEN_TITULO
STRING("Bienvenido")
TOKEN_TEXTO
STRING("Este es mi sitio")
TOKEN_BOTON
STRING("Enviar")
TOKEN_ENLACE
STRING("enviar.html")
TOKEN_FIN_PAGINA
EOF
```

### **PASO 2: PARSER (crea AST)**
```
programa
├── comando
│   └── comandoPagina
│       ├── 'pagina'
│       └── IDENTIFICADOR("MiSitio")
├── comando
│   └── comandoTitulo
│       ├── 'titulo'
│       └── STRING("Bienvenido")
├── comando
│   └── comandoTexto
│       ├── 'texto'
│       └── STRING("Este es mi sitio")
├── comando
│   └── comandoBoton
│       ├── 'boton'
│       ├── STRING("Enviar")
│       ├── 'enlace'
│       └── STRING("enviar.html")
└── comando
    └── comandoFinPagina
        ├── 'fin'
        └── 'pagina'
```

### **PASO 3: VISITOR (recorre AST y genera HTML)**

```
1. visitPrograma(programa)
   ├─ self.html = "<!DOCTYPE html>...<h1>Sistema WebGen</h1>..."
   ├─ visitChildren() → recorre 5 comandos
   │
   ├─ COMANDO 1: visitComandoPagina()
   │  └─ nombre = "MiSitio"
   │  └─ self.html.replace('Sistema WebGen', 'MiSitio')
   │  └─ Ahora: <h1>MiSitio</h1>
   │
   ├─ COMANDO 2: visitComandoTitulo()
   │  └─ titulo = "Bienvenido"
   │  └─ self.html += '<h2>Bienvenido</h2>'
   │
   ├─ COMANDO 3: visitComandoTexto()
   │  └─ texto = "Este es mi sitio"
   │  └─ self.html += '<p>Este es mi sitio</p>'
   │
   ├─ COMANDO 4: visitComandoBoton()
   │  └─ texto = "Enviar", enlace = "enviar.html"
   │  └─ self.html += '<a href="enviar.html" class="boton">Enviar</a>'
   │
   ├─ COMANDO 5: visitComandoFinPagina()
   │  └─ print("✅ Fin de página")
   │
   └─ Cerrar HTML: self.html += '</div></body></html>'

2. return {html, crud, errores, exito}
```

### **PASO 4: HTML FINAL GENERADO**

```html
<!DOCTYPE html>
<html>
<head>
    <title>Sistema WebGen</title>
    <style>
        [... CSS ...]
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>MiSitio</h1>
            <p>Página generada automáticamente por ANTLR</p>
        </div>
        <h2 style="...">Bienvenido</h2>
        <p class="texto">Este es mi sitio</p>
        <a href="enviar.html" class="boton">Enviar</a>
    </div>
</body>
</html>
```

---

## 🔗 FLUJO COMPLETO: COMPILAR_CON_ANTLR()

```python
def compilar_con_antlr(codigo):
    """Orquesta todo el proceso"""
    try:
        # 1. LEXER
        input_stream = InputStream(codigo)
        lexer = WebGenLexer(input_stream)
        
        # 2. PARSER
        stream = CommonTokenStream(lexer)
        parser = WebGenParser(stream)
        arbol = parser.programa()  # ← Crea el AST
        
        # 3. VISITOR
        compilador = CompiladoWebGenANTLR()  # Nueva instancia
        resultado = compilador.visitPrograma(arbol)  # ← Recorre AST
        # ← Después de esta llamada, visitPrograma llamará a
        #   visitChildren(), que llamará a visitComando*() para
        #   cada comando, que generará HTML
        
        return resultado  # {html, crud, errores, exito}
        
    except Exception as e:
        return error_response
```

---

## 🎯 PUNTOS CLAVE DEL VISITOR

| Punto | Explicación |
|-------|-----------|
| **Herencia** | `CompiladoWebGenANTLR` extiende `WebGenVisitor` |
| **Métodos** | Un `visitComando*` por cada comando en la gramática |
| **Entrada** | `ctx` = contexto/nodo del AST |
| **Extracción** | `ctx.STRING()`, `ctx.IDENTIFICADOR()` |
| **Acción** | Modifica `self.html`, `self.crud_data`, `self.errores` |
| **Recursión** | `visitChildren()` llama recursivamente a visit* hijos |
| **Estado** | Flags (`en_menu`, `en_seccion`, etc.) para validación |
| **Retorno** | No retorna nada en visitComando*, modifica estado |
| **Final** | `visitPrograma()` retorna diccionario con HTML final |

---

## 🚀 ¿CÓMO EXTENDER EL VISITOR?

Si quieres agregar un nuevo comando:

### 1. Agregar regla en WebGen.g4:
```antlr
comandoNuevo: 'nuevo' STRING;
```

### 2. Regenerar con ANTLR:
```bash
java -jar antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor WebGen.g4
```

### 3. Implementar visitComandoNuevo en compilador_antlr.py:
```python
def visitComandoNuevo(self, ctx):
    contenido = ctx.STRING().getText()[1:-1]
    self.html += f'<div class="nuevo">{contenido}</div>'
    print(f"✅ Nuevo: {contenido}")
```

¡Listo! El nuevo comando funcionará automáticamente.

---

## 📝 CONCLUSIÓN

El **visitor pattern en ANTLR** es:
- **Elegante**: Separa estructura (AST) de acciones (visitComando*)
- **Modular**: Cada comando tiene su propio método
- **Escalable**: Agregar comandos es fácil
- **Robusto**: Trabajo con AST seguro, no con strings/regex
- **Profesional**: Patrón estándar en compiladores reales
