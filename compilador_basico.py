import re
import json
from datetime import datetime

class CompiladorWeb:
    def __init__(self):
        self.html = ""
        # COMENTADO: self.crud_data = {"database": "", "table": "", "fields": []}
        self.en_menu = False
        self.en_seccion = False
        self.seccion_actual = ""
        self.css_estilos = """
        /* ESTILOS PROFESIONALES MODERNOS */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .card {
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            margin: 20px 0;
            overflow: hidden;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.15);
        }
        
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .header h2 {
            font-size: 1.5em;
            opacity: 0.9;
            font-weight: 300;
        }
        
        .menu {
            background: #f8f9fa;
            padding: 20px;
            border-bottom: 1px solid #e9ecef;
        }
        
        .menu a {
            text-decoration: none;
            color: #495057;
            padding: 12px 20px;
            margin: 0 10px;
            border-radius: 25px;
            transition: all 0.3s ease;
            font-weight: 500;
        }
        
        .menu a:hover {
            background: #667eea;
            color: white;
            transform: scale(1.05);
        }
        
        .contenido {
            padding: 40px;
        }
        
        .seccion {
            margin: 30px 0;
            padding: 25px;
            border-left: 4px solid #667eea;
            background: #f8f9fa;
            border-radius: 10px;
        }
        
        .seccion h3 {
            color: #495057;
            margin-bottom: 15px;
            font-size: 1.3em;
        }
        
        .texto {
            font-size: 1.1em;
            line-height: 1.8;
            color: #6c757d;
            margin: 15px 0;
        }
        
        .linea-simple {
            border-top: 2px solid #e9ecef;
            margin: 30px 0;
        }
        
        .linea-doble {
            border-top: 3px double #667eea;
            margin: 30px 0;
        }
        
        .footer {
            text-align: center;
            padding: 20px;
            background: #343a40;
            color: white;
            margin-top: 40px;
        }
        """
    
    def compilar(self, codigo):
        lineas = codigo.split('\n')
        
        for linea in lineas:
            linea = linea.strip()
            
            if not linea:
                continue
            
            if linea.startswith('pagina '):
                self.procesar_pagina(linea)
            elif linea.startswith('titulo '):
                self.procesar_titulo(linea)
            elif linea.startswith('texto '):
                self.procesar_texto(linea)
            elif linea.startswith('linea '):
                self.procesar_linea(linea)
            elif linea == 'menu':
                self.iniciar_menu()
            elif linea.startswith('opcion '):
                self.procesar_opcion(linea)
            elif linea.startswith('seccion '):
                self.procesar_seccion(linea)
            # COMENTADO: Instrucciones CRUD
            # elif linea.startswith('base_datos '):
            #     self.procesar_base_datos(linea)
            # elif linea.startswith('tabla '):
            #     self.procesar_tabla(linea)
            # elif linea.startswith('campo '):
            #     self.procesar_campo(linea)
            elif linea == 'fin pagina':
                self.finalizar_pagina()
        
        return {
            "html": self.html,
            # COMENTADO: "crud": self.crud_data
            "crud": {}  # Devuelve objeto vacío
        }
    
    def procesar_pagina(self, linea):
        nombre = linea.replace('pagina ', '').strip()
        self.html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{nombre} - Sistema Generado</title>
    <style>{self.css_estilos}</style>
</head>
<body>
    <div class="container">
        <div class="card">
            <div class="header">
                <h1>{nombre}</h1>
                <h2>Sistema generado automáticamente</h2>
            </div>"""
    
    def procesar_titulo(self, linea):
        titulo = re.findall(r'"(.*?)"', linea)[0]
        self.html += f"""
            <div class="contenido">
                <h2 style="color: #667eea; border-bottom: 2px solid #667eea; padding-bottom: 10px; margin-bottom: 20px;">
                    {titulo}
                </h2>"""
    
    def procesar_texto(self, linea):
        texto = re.findall(r'"(.*?)"', linea)[0]
        self.html += f'<p class="texto">{texto}</p>'
    
    def procesar_linea(self, linea):
        tipo = linea.replace('linea ', '').strip()
        clase = "linea-simple" if tipo == "simple" else "linea-doble"
        self.html += f'<div class="{clase}"></div>'
    
    def iniciar_menu(self):
        self.html += """
            <div class="menu">"""
        self.en_menu = True
    
    def procesar_opcion(self, linea):
        if not self.en_menu:
            self.iniciar_menu()
        
        partes = re.findall(r'"(.*?)"', linea)
        if len(partes) >= 2:
            texto = partes[0]
            enlace = partes[1]
            self.html += f'<a href="{enlace}">{texto}</a>'
    
    def procesar_seccion(self, linea):
        if self.en_menu:
            self.html += "</div>"
            self.en_menu = False
        
        tipo_seccion = linea.replace('seccion ', '').strip()
        self.html += f"""
            <div class="seccion">
                <h3>📁 {tipo_seccion.upper()}</h3>"""
        self.en_seccion = True
        self.seccion_actual = tipo_seccion
    
    # COMENTADO: Métodos CRUD
    # def procesar_base_datos(self, linea):
    #     db = linea.replace('base_datos ', '').strip()
    #     self.crud_data["database"] = db
    #     self.html += f"""
    #         <div class="crud-info">
    #             <h4>🗃️ CONFIGURACIÓN DE BASE DE DATOS</h4>
    #             <p><strong>Base de datos:</strong> {db}</p>"""
    # 
    # def procesar_tabla(self, linea):
    #     tabla = linea.replace('tabla ', '').strip()
    #     self.crud_data["table"] = tabla
    #     self.html += f'<p><strong>Tabla:</strong> {tabla}</p>'
    # 
    # def procesar_campo(self, linea):
    #     campo = linea.replace('campo ', '').strip()
    #     self.crud_data["fields"].append(campo)
    #     self.html += f'<span class="campo-chip">{campo}</span>'
    
    def finalizar_pagina(self):
        if self.en_menu:
            self.html += "</div>"
        if self.en_seccion:
            self.html += "</div>"
        
        # Cerrar contenido y agregar footer
        self.html += """
            </div> <!-- cierre de contenido -->
        </div> <!-- cierre de card -->
        
        <div class="footer">
            <p>🛠️ Página generada automáticamente con WebGen Compiler</p>
            <p>📅 Fecha de generación: """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """</p>
        </div>
    </div> <!-- cierre de container -->
</body>
</html>"""

# PROBAR EL COMPILADOR
def main():
    compilador = CompiladorWeb()
    
    # Programa de ejemplo SIN CRUD
    programa_ejemplo = """
pagina MiSitioWeb
titulo "Mi Página Personal"
linea doble

menu
opcion "🏠 Inicio" enlace "index.html"
opcion "📝 Blog" enlace "blog.html" 
opcion "📞 Contacto" enlace "contacto.html"

texto "Bienvenido a mi sitio web personal. Aquí comparto mis proyectos e ideas."

seccion SobreMi
texto "Soy un desarrollador apasionado por la tecnología."
texto "Me encanta crear soluciones innovadoras."

seccion Proyectos
texto "Algunos de mis proyectos recientes:"
texto "• Sistema de gestión web"
texto "• Aplicación móvil"
texto "• Plataforma e-learning"

fin pagina
"""
    
    resultado = compilador.compilar(programa_ejemplo)
    
    # Guardar solo el HTML
    with open("pagina_generada.html", "w", encoding="utf-8") as f:
        f.write(resultado["html"])
    
    print("✅ ¡HTML generado exitosamente!")
    print("📄 Archivo: pagina_generada.html")

if __name__ == "__main__":
    main()