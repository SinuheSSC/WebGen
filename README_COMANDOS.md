# 🎨 WebGen - Referencia Completa de Comandos v2.0

## Descripción General
WebGen es un lenguaje de dominio específico (DSL) que permite generar páginas HTML profesionales sin escribir código HTML directo. El compilador traduce comandos simples en HTML+CSS completamente funcional.

---

## 📋 Comandos Disponibles

### 1. **ESTRUCTURA BÁSICA**

#### `pagina <nombre>`
- **Descripción**: Inicia una nueva página web
- **Parámetro**: Nombre de la página (sin comillas)
- **Ejemplo**: `pagina MiSitioWeb`
- **Nota**: Debe ser el primer comando

#### `fin pagina`
- **Descripción**: Finaliza la página y cierra todos los contenedores abiertos
- **Parámetro**: Ninguno
- **Ejemplo**: `fin pagina`
- **Nota**: Debe ser el último comando

---

### 2. **CONTENIDO DE TEXTO**

#### `titulo "Texto"`
- **Descripción**: Añade un título/encabezado principal
- **Parámetro**: Texto entre comillas dobles
- **Ejemplo**: `titulo "Mi Página Personal"`
- **Estilo**: Azul oscuro con borde inferior

#### `subtitulo "Texto"` ⭐ NUEVO
- **Descripción**: Añade un subtítulo secundario
- **Parámetro**: Texto entre comillas dobles
- **Ejemplo**: `subtitulo "Bienvenido a mi sitio"`
- **Estilo**: Gris oscuro con borde inferior

#### `texto "Texto"`
- **Descripción**: Añade un párrafo de contenido
- **Parámetro**: Texto entre comillas dobles
- **Ejemplo**: `texto "Bienvenido a mi sitio web."`
- **Nota**: Soporta múltiples párrafos consecutivos

#### `linea simple` / `linea doble`
- **Descripción**: Inserta una línea separadora
- **Parámetro**: `simple` (línea fina) o `doble` (línea más gruesa)
- **Ejemplo**: `linea doble`
- **Uso**: Separar secciones

---

### 3. **NAVEGACIÓN Y ENLACES**

#### `menu`
- **Descripción**: Inicia un bloque de menú
- **Parámetro**: Ninguno
- **Ejemplo**: `menu`
- **Nota**: Seguir con comandos `opcion`

#### `opcion "Texto" enlace "url"`
- **Descripción**: Añade una opción dentro del menú
- **Parámetros**: 
  - "Texto": El texto del enlace (entre comillas)
  - "url": La dirección URL (entre comillas)
- **Ejemplo**: `opcion "🏠 Inicio" enlace "index.html"`
- **Estilo**: Enlaces azules con efecto hover

#### `enlace "Texto" enlace "url"` ⭐ NUEVO
- **Descripción**: Crea un enlace simple (fuera del menú)
- **Parámetros**: 
  - "Texto": El texto del enlace
  - "url": La dirección URL
- **Ejemplo**: `enlace "Ver más" enlace "projects.html"`
- **Estilo**: Enlace azul con subrayado en hover

#### `boton "Texto" enlace "url"` ⭐ NUEVO
- **Descripción**: Crea un botón destacado/call-to-action
- **Parámetros**: 
  - "Texto": Texto del botón
  - "url": Dirección URL
- **Ejemplo**: `boton "📥 Descargar CV" enlace "cv.pdf"`
- **Estilo**: Botón con gradiente azul/púrpura, efecto hover

---

### 4. **CONTENEDORES**

#### `seccion <nombre>`
- **Descripción**: Inicia una sección de contenido
- **Parámetro**: Nombre de la sección (sin comillas)
- **Ejemplo**: `seccion SobreMi`
- **Nota**: Se cierra automáticamente al encontrar `fin pagina`, `tarjeta` u otra `seccion`
- **Estilo**: Recuadro con borde azul izquierdo

#### `tarjeta "Título"` ⭐ NUEVO
- **Descripción**: Crea una tarjeta/card destacada
- **Parámetro**: Título de la tarjeta (entre comillas)
- **Ejemplo**: `tarjeta "Proyecto Destacado"`
- **Nota**: Debe cerrarse con `fin tarjeta`

#### `fin tarjeta` ⭐ NUEVO
- **Descripción**: Cierra la tarjeta abierta
- **Parámetro**: Ninguno
- **Ejemplo**: `fin tarjeta`

---

### 5. **ELEMENTOS MULTIMEDIA**

#### `imagen "url"` ⭐ NUEVO
- **Descripción**: Inserta una imagen
- **Parámetro**: URL de la imagen (entre comillas)
- **Ejemplo**: `imagen "https://ejemplo.com/foto.jpg"`
- **Nota**: Se mostrará responsiva con max-width: 100%
- **Estilo**: Sombra suave, bordes redondeados

---

### 6. **LISTAS**

#### `lista "Item1, Item2, Item3"` ⭐ NUEVO
- **Descripción**: Crea una lista con viñetas
- **Parámetro**: Items separados por comas (entre comillas)
- **Ejemplo**: `lista "HTML5, CSS3, JavaScript, Python"`
- **Nota**: Se convierte en `<ul><li>` automáticamente
- **Estilo**: Viñetas con espaciado adecuado

---

### 7. **CRUD (Base de datos) - AVANZADO**

#### `base_datos <nombre>`
- **Descripción**: Declara el nombre de la base de datos
- **Parámetro**: Nombre de la BD (sin comillas)
- **Ejemplo**: `base_datos EmpresaDB`
- **Estado**: Parcialmente soportado (se captura pero no se persiste)

#### `tabla <nombre>`
- **Descripción**: Declara el nombre de la tabla
- **Parámetro**: Nombre de la tabla (sin comillas)
- **Ejemplo**: `tabla Empleados`

#### `campo <nombre>`
- **Descripción**: Declara un campo de la tabla
- **Parámetro**: Nombre del campo (sin comillas)
- **Ejemplo**: `campo Nombre_Completo`
- **Nota**: Los campos se muestran como chips verdes en el HTML

---

## 📝 EJEMPLO COMPLETO

```
pagina MiSitioWeb
titulo "Mi Página Personal"
subtitulo "Bienvenido a WebGen v2.0"
linea doble

menu
opcion "🏠 Inicio" enlace "index.html"
opcion "📝 Blog" enlace "blog.html"
opcion "📞 Contacto" enlace "contacto.html"

texto "Bienvenido a mi sitio web personal."

boton "📥 Descargar CV" enlace "cv.pdf"
boton "🔗 LinkedIn" enlace "linkedin.com"

seccion SobreMi
texto "Soy desarrollador web apasionado."
lista "HTML5, CSS3, JavaScript, Python"

tarjeta "Proyecto Destacado"
texto "Sistema de gestión web integrado."
imagen "https://via.placeholder.com/300x200?text=Proyecto"
fin tarjeta

seccion Proyectos
subtitulo "Mis últimos trabajos"
lista "Aplicación web, API REST, Sistema CRUD"

enlace "Ver más" enlace "projects.html"

fin pagina
```

---

## 🎨 ESTILOS POR DEFECTO

| Elemento | Color | Detalles |
|----------|-------|----------|
| **Botones** | Gradiente azul/púrpura | Efecto hover con sombra |
| **Enlaces** | Azul (#667eea) | Subrayado en hover |
| **Secciones** | Gris claro con borde azul | Redondeado |
| **Tarjetas** | Blanco con borde azul | Sombra suave |
| **Imágenes** | 100% ancho | Sombra y bordes redondeados |
| **Listas** | Gris oscuro | Viñetas estándar |

---

## ⚙️ CÓMO USAR

### 1. **Arrancar el servidor**
```bash
python servidor_universal.py
```

### 2. **Abrir el IDE**
- Ir a `http://localhost:8000` en el navegador

### 3. **Escribir código**
- Usar los comandos en el panel izquierdo del IDE

### 4. **Compilar**
- Hacer clic en "Compilar y Generar" o esperar compilación automática

### 5. **Descargar**
- Hacer clic en "Descargar HTML" para guardar en tu equipo

---

## 🐛 REGLAS Y LIMITACIONES

1. **Comillas**: Usar comillas dobles `"..."` para textos con espacios
2. **Orden**: Respetar el orden: `pagina` → comandos → `fin pagina`
3. **Nombres**: Los nombres de página, sección, tabla (sin comillas) no pueden tener espacios
4. **URLs**: Las URLs deben estar entre comillas y ser válidas
5. **Items en lista**: Separar con comas y espacios: `"Item1, Item2, Item3"`

---

## 📚 VERSIÓN

- **WebGen v2.0** - Compilador Universal con 6 nuevos comandos
- **Fecha**: Diciembre 2025
- **Autor**: Tu nombre

---

## 💡 PRÓXIMAS CARACTERÍSTICAS

- [ ] Tabla HTML con comando `tabla` (para datos)
- [ ] Colores personalizados con `color`
- [ ] Videos embebidos con `video`
- [ ] Formularios automáticos
- [ ] Temas predefinidos (claro, oscuro, minimalista)

---

**¡Happy WebGen! 🚀**
