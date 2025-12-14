# Generated from WebGen.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .WebGenParser import WebGenParser
else:
    from WebGenParser import WebGenParser

# This class defines a complete generic visitor for a parse tree produced by WebGenParser.

class WebGenVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by WebGenParser#programa.
    def visitPrograma(self, ctx:WebGenParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comando.
    def visitComando(self, ctx:WebGenParser.ComandoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoPagina.
    def visitComandoPagina(self, ctx:WebGenParser.ComandoPaginaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoFinPagina.
    def visitComandoFinPagina(self, ctx:WebGenParser.ComandoFinPaginaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoTitulo.
    def visitComandoTitulo(self, ctx:WebGenParser.ComandoTituloContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoSubtitulo.
    def visitComandoSubtitulo(self, ctx:WebGenParser.ComandoSubtituloContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoTexto.
    def visitComandoTexto(self, ctx:WebGenParser.ComandoTextoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoLinea.
    def visitComandoLinea(self, ctx:WebGenParser.ComandoLineaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoMenu.
    def visitComandoMenu(self, ctx:WebGenParser.ComandoMenuContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoOpcion.
    def visitComandoOpcion(self, ctx:WebGenParser.ComandoOpcionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoEnlace.
    def visitComandoEnlace(self, ctx:WebGenParser.ComandoEnlaceContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoBoton.
    def visitComandoBoton(self, ctx:WebGenParser.ComandoBotonContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoSeccion.
    def visitComandoSeccion(self, ctx:WebGenParser.ComandoSeccionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoTarjeta.
    def visitComandoTarjeta(self, ctx:WebGenParser.ComandoTarjetaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoFinTarjeta.
    def visitComandoFinTarjeta(self, ctx:WebGenParser.ComandoFinTarjetaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoImagen.
    def visitComandoImagen(self, ctx:WebGenParser.ComandoImagenContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoLista.
    def visitComandoLista(self, ctx:WebGenParser.ComandoListaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoBaseDatos.
    def visitComandoBaseDatos(self, ctx:WebGenParser.ComandoBaseDatosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoTabla.
    def visitComandoTabla(self, ctx:WebGenParser.ComandoTablaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WebGenParser#comandoCampo.
    def visitComandoCampo(self, ctx:WebGenParser.ComandoCampoContext):
        return self.visitChildren(ctx)



del WebGenParser