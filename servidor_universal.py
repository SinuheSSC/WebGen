from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import urllib.parse
import os
from compilador_antlr import compilar_con_antlr

# LA CLASE CompiladorUniversal QUEDA ELIMINADA
# Se usa solo compilador_antlr.py con ANTLR que es más robusto y mantenible

class UniversalHandler(SimpleHTTPRequestHandler):
    
    def do_GET(self):
        if self.path == '/':
            self.path = '/ide_profesional.html'
        return super().do_GET()
    
    def do_POST(self):
        if self.path == '/compilar':
            try:
                # Leer datos crudos
                content_length = int(self.headers.get('Content-Length', 0))
                raw_data = self.rfile.read(content_length).decode('utf-8')
                
                print("📦 DATOS RECIBIDOS:")
                print("=" * 40)
                print(raw_data)
                print("=" * 40)
                
                # Intentar diferentes métodos de parseo
                codigo = ""
                
                # Método 1: JSON directo
                try:
                    data = json.loads(raw_data)
                    codigo = data.get('codigo', '')
                    print("✅ Parseado como JSON")
                except:
                    # Método 2: Form-data
                    if 'codigo' in raw_data:
                        # Buscar el contenido después de codigo
                        lines = raw_data.split('\r\n')
                        in_code = False
                        code_lines = []
                        
                        for line in lines:
                            if 'codigo' in line and not in_code:
                                in_code = True
                                # Extraer de la misma línea si existe
                                if '"' in line:
                                    content = line.split('"')[1]
                                    code_lines.append(content)
                                continue
                            
                            if in_code:
                                if '------' in line:  # Fin del form
                                    break
                                if line and not line.startswith('Content-'):
                                    code_lines.append(line)
                        
                        codigo = '\n'.join(code_lines).strip()
                        print("✅ Parseado como Form-data")
                
                # Método 3: Texto plano
                if not codigo:
                    codigo = raw_data.strip()
                    print("✅ Parseado como texto plano")
                
                print("🔍 CÓDIGO EXTRAÍDO:")
                print("=" * 40)
                print(codigo)
                print("=" * 40)
                
                # Compilar usando ANTLR (único compilador)
                print("🔧 Compilando con ANTLR...")
                resultado = compilar_con_antlr(codigo)
                
                # Guardar archivos
                with open("pagina_generada.html", "w", encoding="utf-8") as f:
                    f.write(resultado["html"])
                
               # with open("crud_spec.json", "w", encoding="utf-8") as f:
                #    json.dump(resultado["crud"], f, indent=2, ensure_ascii=False)
                
                # Responder
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                respuesta = {
                    "success": True,
                    "html": resultado["html"],
                    "errores": resultado.get("errores", []),
                    "exito": resultado.get("exito", True),
                    "message": f"✅ Compilado sin errores!" if resultado.get("exito") else f"⚠️ Compilado con {len(resultado.get('errores', []))} error(es)"
                }
                
                self.wfile.write(json.dumps(respuesta).encode())
                print("✅ Respuesta enviada al IDE")
                
            except Exception as e:
                print(f"❌ ERROR: {e}")
                import traceback
                traceback.print_exc()
                
                self.send_response(200)  # Siempre 200 para que el IDE no falle
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                # Enviar respuesta de error pero exitosa
                respuesta_error = {
                    "success": True,
                    "html": "<h1>Error en compilación</h1><p>Pero el servidor respondió</p>",
                    "crud": {"database": "Error", "table": "Error", "fields": []},
                    "message": "⚠️ Error pero servidor funcionando"
                }
                self.wfile.write(json.dumps(respuesta_error).encode())

def main():
    port = 8000
    server = HTTPServer(('localhost', port), UniversalHandler)
    
    print("🌐 SERVIDOR UNIVERSAL WEBGEN")
    print("=" * 50)
    print(f"📍 http://localhost:{port}")
    print("🔄 ACEPTA: JSON, Form-data y Texto plano")
    print("🐛 MODO DEBUG ACTIVADO")
    print("⏹️  Ctrl+C para detener")
    print("=" * 50)
    
    server.serve_forever()

if __name__ == "__main__":
    main()