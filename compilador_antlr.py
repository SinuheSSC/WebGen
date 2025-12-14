"""
Compilador WebGen basado en ANTLR
Utiliza el lexer y parser generados automáticamente por ANTLR
"""

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener
from WebGenLexer import WebGenLexer
from WebGenParser import WebGenParser
from WebGenVisitor import WebGenVisitor


class CompiladoWebGenANTLR(WebGenVisitor):
    """Visitor que genera HTML a partir del AST de ANTLR"""
    
    def __init__(self):
        self.html = ""
        self.crud_data = {"database": "", "table": "", "fields": []}
        self.errores = []
        self.en_menu = False
        self.en_seccion = False
        self.en_crud = False
    
    def visitPrograma(self, ctx):
        """Punto de entrada: procesa todos los comandos"""
        print("🚀 COMPILANDO CON ANTLR...")
        
        # HTML base
        self.html = """<!DOCTYPE html>
<html>
<head>
    <title>Sistema WebGen</title>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }
        .container { max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); }
        .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center; margin-bottom: 20px; }
        .menu { background: #f8f9fa; padding: 15px; border-radius: 8px; margin: 15px 0; }
        .menu a { color: #495057; text-decoration: none; margin: 0 15px; padding: 8px 15px; border-radius: 20px; transition: all 0.3s; }
        .menu a:hover { background: #667eea; color: white; }
        .seccion { border-left: 4px solid #667eea; padding: 20px; margin: 20px 0; background: #f8f9fa; border-radius: 0 8px 8px 0; }
        .campo { display: inline-block; background: #28a745; color: white; padding: 8px 15px; margin: 5px; border-radius: 20px; font-size: 0.9em; }
        .crud-info { background: #e7f3ff; padding: 20px; border-radius: 8px; margin: 20px 0; border: 1px solid #b3d9ff; }
        .texto { line-height: 1.6; margin: 15px 0; color: #495057; }
        .boton { display: inline-block; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 12px 25px; border-radius: 8px; text-decoration: none; margin: 10px 5px 10px 0; transition: all 0.3s; cursor: pointer; border: none; font-weight: 600; }
        .boton:hover { transform: translateY(-2px); box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4); }
        .tarjeta { background: #f8f9fa; border: 2px solid #667eea; border-radius: 12px; padding: 20px; margin: 20px 0; }
        .tarjeta h4 { color: #667eea; margin-bottom: 10px; }
        .imagen-webgen { max-width: 100%; height: auto; border-radius: 10px; margin: 15px 0; box-shadow: 0 5px 15px rgba(0,0,0,0.1); }
        .enlace-simple { color: #667eea; text-decoration: none; font-weight: 500; margin: 10px 0; display: inline-block; }
        .enlace-simple:hover { text-decoration: underline; }
        .subtitulo { font-size: 1.3em; color: #495057; margin: 20px 0 10px 0; font-weight: 600; border-bottom: 2px solid #e9ecef; padding-bottom: 8px; }
        .lista-webgen { margin: 15px 0; padding-left: 25px; }
        .lista-webgen li { margin: 8px 0; color: #495057; line-height: 1.6; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Sistema WebGen</h1>
            <p>Página generada automáticamente por ANTLR</p>
        </div>
"""
        
        # Visitar todos los comandos
        self.visitChildren(ctx)
        
        # Cerrar etiquetas abiertas
        if self.en_menu:
            self.html += '</div>'
        if self.en_seccion:
            self.html += '</div>'
        if self.en_crud:
            self.html += '</div></div>'
        
        self.html += """
    </div>
</body>
</html>"""
        
        return {
            "html": self.html,
            "crud": self.crud_data,
            "errores": self.errores,
            "exito": len(self.errores) == 0
        }
    
    # Comandos estructura básica
    def visitComandoPagina(self, ctx):
        nombre = ctx.IDENTIFICADOR().getText()
        self.html = self.html.replace('Sistema WebGen', nombre)
        print(f"✅ Página: {nombre}")
    
    def visitComandoFinPagina(self, ctx):
        print("✅ Fin de página")
    
    # Comandos de contenido
    def visitComandoTitulo(self, ctx):
        titulo = ctx.STRING().getText()[1:-1]  # Remover comillas
        self.html += f'<h2 style="color: #333; border-bottom: 2px solid #667eea; padding-bottom: 10px;">{titulo}</h2>'
        print(f"✅ Título: {titulo}")
    
    def visitComandoSubtitulo(self, ctx):
        subtitulo = ctx.STRING().getText()[1:-1]
        self.html += f'<h4 class="subtitulo">{subtitulo}</h4>'
        print(f"✅ Subtítulo: {subtitulo}")
    
    def visitComandoTexto(self, ctx):
        texto = ctx.STRING().getText()[1:-1]
        self.html += f'<p class="texto">{texto}</p>'
        print(f"✅ Texto: {texto}")
    
    def visitComandoLinea(self, ctx):
        tipo = ctx.getChild(1).getText()  # simple o doble
        estilo = "3px double #667eea" if tipo == "doble" else "1px solid #ddd"
        self.html += f'<hr style="border: {estilo}; margin: 30px 0;">'
        print(f"✅ Línea: {tipo}")
    
    # Comandos de navegación
    def visitComandoMenu(self, ctx):
        self.html += '<div class="menu">'
        self.en_menu = True
        print("✅ Menú iniciado")
    
    def visitComandoOpcion(self, ctx):
        if not self.en_menu:
            # Usar la información del token de inicio para línea/columna
            token = ctx.start
            line = getattr(token, 'line', None)
            column = getattr(token, 'column', None)
            self.errores.append({
                "linea": line,
                "columna": column,
                "error": "El comando 'opcion' debe estar dentro de un bloque 'menu'"
            })
            return
        
        strings = ctx.STRING()
        texto = strings[0].getText()[1:-1]
        enlace = strings[1].getText()[1:-1]
        self.html += f'<a href="{enlace}">{texto}</a>'
        print(f"✅ Opción: {texto}")
    
    def visitComandoEnlace(self, ctx):
        strings = ctx.STRING()
        texto = strings[0].getText()[1:-1]
        url = strings[1].getText()[1:-1]
        self.html += f'<a href="{url}" class="enlace-simple">{texto}</a>'
        print(f"✅ Enlace: {texto}")
    
    def visitComandoBoton(self, ctx):
        strings = ctx.STRING()
        texto = strings[0].getText()[1:-1]
        enlace = strings[1].getText()[1:-1]
        self.html += f'<a href="{enlace}" class="boton">{texto}</a>'
        print(f"✅ Botón: {texto}")
    
    # Componentes
    def visitComandoSeccion(self, ctx):
        if self.en_menu:
            self.html += '</div>'
            self.en_menu = False
        
        seccion = ctx.IDENTIFICADOR().getText()
        self.html += f'<div class="seccion"><h3>🔹 {seccion.upper()}</h3>'
        self.en_seccion = True
        print(f"✅ Sección: {seccion}")
    
    def visitComandoTarjeta(self, ctx):
        titulo = ctx.STRING().getText()[1:-1]
        self.html += f'<div class="tarjeta"><h4>🎨 {titulo}</h4>'
        print(f"✅ Tarjeta: {titulo}")
    
    def visitComandoFinTarjeta(self, ctx):
        self.html += '</div>'
        print("✅ Tarjeta cerrada")
    
    def visitComandoImagen(self, ctx):
        url = ctx.STRING().getText()[1:-1]
        self.html += f'<img src="{url}" alt="imagen" class="imagen-webgen">'
        print(f"✅ Imagen: {url}")
    
    def visitComandoLista(self, ctx):
        items_str = ctx.STRING().getText()[1:-1]
        items = [item.strip() for item in items_str.split(',')]
        self.html += '<ul class="lista-webgen">'
        for item in items:
            self.html += f'<li>{item}</li>'
        self.html += '</ul>'
        print(f"✅ Lista con {len(items)} items")
    
    # CRUD
    def visitComandoBaseDatos(self, ctx):
        db = ctx.IDENTIFICADOR().getText()
        self.crud_data["database"] = db
        self.html += f'<div class="crud-info"><h4>🗃️ BASE DE DATOS: {db}</h4>'
        self.en_crud = True
        print(f"✅ BD: {db}")
    
    def visitComandoTabla(self, ctx):
        tabla = ctx.IDENTIFICADOR().getText()
        self.crud_data["table"] = tabla
        self.html += f'<p><strong>📋 Tabla:</strong> {tabla}</p><div style="margin-top: 10px;">'
        print(f"✅ Tabla: {tabla}")
    
    def visitComandoCampo(self, ctx):
        campo = ctx.IDENTIFICADOR().getText()
        self.crud_data["fields"].append(campo)
        self.html += f'<span class="campo">📌 {campo}</span>'
        print(f"✅ Campo: {campo}")


def compilar_con_antlr(codigo):
    """Función principal que compila código WebGen usando ANTLR"""
    try:
        # Recoger errores léxicos/sintácticos en esta lista
        collected_errors = []

        class CollectingErrorListener(ErrorListener):
            def __init__(self, errors_list):
                super().__init__()
                self.errors = errors_list

            def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
                # Formato uniforme con errores semánticos
                self.errors.append({
                    "linea": line,
                    "columna": column,
                    "error": msg
                })

        # Crear input stream
        input_stream = InputStream(codigo)
        
        # Crear lexer
        lexer = WebGenLexer(input_stream)
        # Instalar listener para capturar errores léxicos
        lexer.removeErrorListeners()
        lexer.addErrorListener(CollectingErrorListener(collected_errors))
        
        # Crear stream de tokens
        stream = CommonTokenStream(lexer)
        
        # Crear parser
        parser = WebGenParser(stream)
        # Instalar listener para capturar errores sintácticos
        parser.removeErrorListeners()
        parser.addErrorListener(CollectingErrorListener(collected_errors))
        
        # Parsear - obtener árbol de sintaxis
        arbol = parser.programa()
        
        # Crear visitor y visitar el árbol
        compilador = CompiladoWebGenANTLR()
        resultado = compilador.visitPrograma(arbol)
        # Combinar errores léxicos/sintácticos (collected_errors) con los errores
        # semánticos recogidos por el visitor (resultado['errores']).
        resultado_errores = []
        if collected_errors:
            resultado_errores.extend(collected_errors)
        if isinstance(resultado.get('errores'), list):
            resultado_errores.extend(resultado.get('errores'))
        resultado['errores'] = resultado_errores
        resultado['exito'] = len(resultado_errores) == 0
        
        print(f"✅ COMPILACIÓN EXITOSA: {len(resultado['crud']['fields'])} campos")
        return resultado
        
    except Exception as e:
        print(f"❌ ERROR DE COMPILACIÓN: {e}")
        return {
            "html": f"<h1>Error de compilación</h1><p>{str(e)}</p>",
            "crud": {"database": "", "table": "", "fields": []},
            "errores": [{"error": str(e)}],
            "exito": False
        }


if __name__ == "__main__":
    # Ejemplo de uso
    codigo_prueba = """
    pagina MiSitio
    titulo "Bienvenido"
    texto "Este es un sitio generado con ANTLR"
    menu
    opcion "Inicio" enlace "index.html"
    opcion "Contacto" enlace "contact.html"
    fin pagina
    """
    
    resultado = compilar_con_antlr(codigo_prueba)
    
    # Guardar HTML
    with open("pagina_antlr.html", "w", encoding="utf-8") as f:
        f.write(resultado["html"])
    
    print("\n✅ Página guardada en pagina_antlr.html")
