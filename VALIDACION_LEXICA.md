# Validación Léxica en WebGen

## Descripción General

WebGen implementa un **analizador léxico robusto basado en expresiones regulares** que valida la sintaxis de cada línea de código antes de compilarla. Si una línea no cumple con la gramática esperada, se genera un error detallado que se muestra inmediatamente en el IDE.

---

## Reglas Léxicas por Comando

Cada comando tiene un patrón regex que define su sintaxis exacta. El compilador valida contra estos patrones:

### 1. **pagina**
- **Patrón**: `^pagina\s+([A-Za-z0-9_]+)\s*$`
- **Ejemplo válido**: `pagina MiSitio`
- **Ejemplo inválido**: `pagina "Mi Sitio"` (sin comillas, pero el identificador no puede tener espacios)
- **Error si**: No incluye nombre o el nombre tiene caracteres especiales

### 2. **titulo**
- **Patrón**: `^titulo\s+"([^"]*)"\s*$`
- **Ejemplo válido**: `titulo "Mi Página"`
- **Ejemplo inválido**: `titulo Mi Página` (falta comillas)
- **Error si**: El texto no está entre comillas dobles

### 3. **texto**
- **Patrón**: `^texto\s+"([^"]*)"\s*$`
- **Ejemplo válido**: `texto "Contenido descriptivo"`
- **Ejemplo inválido**: `texto Contenido` (falta comillas)
- **Error si**: El texto no está entre comillas

### 4. **linea**
- **Patrón**: `^linea\s+(simple|doble)\s*$`
- **Ejemplo válido**: `linea doble`
- **Ejemplo inválido**: `linea triple` (solo "simple" y "doble" son válidos)
- **Error si**: No especifica "simple" o "doble"

### 5. **boton / enlace / opcion**
- **Patrón**: `^boton\s+"([^"]*)"\s+enlace\s+"([^"]*)"\s*$`
- **Ejemplo válido**: `boton "Descargar" enlace "archivo.pdf"`
- **Ejemplo inválido**: `boton "Descargar" "archivo.pdf"` (falta palabra clave "enlace")
- **Error si**: Faltan comillas, falta la palabra clave "enlace", o formato incorrecto

### 6. **seccion**
- **Patrón**: `^seccion\s+([A-Za-z0-9_]+)\s*$`
- **Ejemplo válido**: `seccion SobreMi`
- **Ejemplo inválido**: `seccion "Sobre Mi"` (sin comillas, pero no puede tener espacios)
- **Error si**: El identificador contiene caracteres no permitidos

### 7. **tarjeta**
- **Patrón**: `^tarjeta\s+"([^"]*)"\s*$`
- **Ejemplo válido**: `tarjeta "Mi Proyecto"`
- **Ejemplo inválido**: `tarjeta Mi Proyecto` (falta comillas)
- **Error si**: El título no está entre comillas

### 8. **imagen**
- **Patrón**: `^imagen\s+"([^"]*)"\s*$`
- **Ejemplo válido**: `imagen "https://ejemplo.com/foto.jpg"`
- **Ejemplo inválido**: `imagen https://ejemplo.com/foto.jpg` (falta comillas)
- **Error si**: La URL no está entre comillas

### 9. **lista**
- **Patrón**: `^lista\s+"([^"]*)"\s*$`
- **Ejemplo válido**: `lista "Item1, Item2, Item3"`
- **Ejemplo inválido**: `lista Item1, Item2` (falta comillas)
- **Error si**: Los items no están entre comillas

### 10. **base_datos / tabla / campo**
- **Patrón**: `^base_datos\s+([A-Za-z0-9_]+)\s*$`
- **Ejemplo válido**: `base_datos EmpresaDB`
- **Ejemplo inválido**: `base_datos "Empresa DB"` (sin comillas, pero no puede tener espacios)
- **Error si**: El identificador es inválido

### 11. **menu / fin pagina / fin tarjeta**
- **Patrón**: Coincidencia exacta
- **Ejemplo válido**: `menu`, `fin pagina`, `fin tarjeta`
- **Ejemplo inválido**: `Menu`, `FIN PAGINA` (case-sensitive)
- **Error si**: La sintaxis exacta no coincide (mayúsculas/minúsculas importa)

---

## Mensajes de Error

Cuando se detecta un error léxico, el IDE muestra:

1. **Número de línea**: Dónde se encontró el error
2. **Tipo de error**: Descripción del problema
3. **Contenido de la línea**: El código exacto que falla
4. **Sugerencia**: Cómo corregirlo

**Ejemplo de error en el IDE:**

```
❌ Línea 5: Comando no reconocido o sintaxis incorrecta. Verifica comillas y parámetros.
📝 Contenido: titulo Mi Página
💡 Verifica que el texto esté entre comillas dobles: "..."
```

---

## Implementación (Cómo funciona internamente)

El compilador (`CompiladorUniversal`) implementa un **lexer basado en regex**:

```python
def validar_linea(self, numero_linea, linea):
    """Valida una línea contra los patrones léxicos."""
    for comando, patron in self.PATTERNS.items():
        match = re.match(patron, linea)
        if match:
            return True, comando, match.groups()
    return False, None, None

def reporte_error(self, numero_linea, linea, motivo):
    """Registra un error con número de línea y sugerencia."""
    error = {
        "linea": numero_linea,
        "contenido": linea,
        "error": motivo,
        "sugerencia": self._generar_sugerencia(linea, motivo)
    }
    self.errores.append(error)
```

Cada línea se valida **antes de compilarla**. Si pasa la validación, se procesa; si no, se registra el error y se continúa.

---

## Ventajas de la Validación Léxica

1. **Detección temprana de errores**: Los errores se reportan línea por línea, no al final.
2. **Mensajes claros**: El usuario sabe exactamente dónde está el problema.
3. **Sugerencias automáticas**: Se proponen correcciones basadas en el tipo de error.
4. **Robustez**: Usa regex en lugar de `split('"')`, evitando fallos por comillas mal posicionadas.
5. **Mantenibilidad**: Los patrones están centralizados en un diccionario, fácil de extender.

---

## Casos de Uso Comunes de Errores

| Problema | Causa | Solución |
|----------|-------|----------|
| `titulo Mi Página` | Falta comillas | Cambiar a `titulo "Mi Página"` |
| `boton "Descargar" "archivo.pdf"` | Falta palabra clave "enlace" | Cambiar a `boton "Descargar" enlace "archivo.pdf"` |
| `Menu` | Case-sensitivity (mayúscula) | Cambiar a `menu` (minúscula) |
| `pagina "Mi Sitio"` | Identificador con comillas | Cambiar a `pagina MiSitio` (sin comillas) |
| `linea triple` | Valor inválido | Cambiar a `linea simple` o `linea doble` |

---

## Próximas Mejoras (Sugeridas)

- [ ] Soporte para comentarios: ignorar líneas que empiezan con `#`
- [ ] Comillas escapadas: permitir `\"` dentro de QUOTED_TEXT
- [ ] Mensajes de error multiidioma (español/inglés)
- [ ] Tests unitarios para cada patrón regex
- [ ] Validación contextual (ej.: `opcion` debe estar dentro de `menu`)

---

**Fecha de implementación**: Diciembre 2025  
**Versión**: WebGen 2.0+  
**Estado**: Activo y funcional
