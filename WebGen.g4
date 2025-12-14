// Gramática ANTLR para WebGen DSL
grammar WebGen;

// Punto de entrada
programa: comando+ EOF;

// Comandos válidos
comando
    : comandoPagina
    | comandoTitulo
    | comandoSubtitulo
    | comandoTexto
    | comandoLinea
    | comandoMenu
    | comandoOpcion
    | comandoEnlace
    | comandoBoton
    | comandoSeccion
    | comandoTarjeta
    | comandoFinTarjeta
    | comandoImagen
    | comandoLista
    | comandoBaseDatos
    | comandoTabla
    | comandoCampo
    | comandoFinPagina
    ;

// Estructura básica
comandoPagina: 'pagina' IDENTIFICADOR;
comandoFinPagina: 'fin' 'pagina';

// Contenido de texto
comandoTitulo: 'titulo' STRING;
comandoSubtitulo: 'subtitulo' STRING;
comandoTexto: 'texto' STRING;
comandoLinea: 'linea' ('simple' | 'doble');

// Navegación
comandoMenu: 'menu';
comandoOpcion: 'opcion' STRING 'enlace' STRING;
comandoEnlace: 'enlace' STRING 'enlace' STRING;
comandoBoton: 'boton' STRING 'enlace' STRING;

// Componentes
comandoSeccion: 'seccion' IDENTIFICADOR;
comandoTarjeta: 'tarjeta' STRING;
comandoFinTarjeta: 'fin' 'tarjeta';
comandoImagen: 'imagen' STRING;
comandoLista: 'lista' STRING;

// CRUD
comandoBaseDatos: 'base_datos' IDENTIFICADOR;
comandoTabla: 'tabla' IDENTIFICADOR;
comandoCampo: 'campo' IDENTIFICADOR;

// Tokens
IDENTIFICADOR: [a-zA-Z_][a-zA-Z0-9_]*;
STRING: '"' (~["\\\r\n] | '\\' .)* '"';
WS: [ \t\r\n]+ -> skip;
COMMENT: '#' ~[\r\n]* -> skip;
