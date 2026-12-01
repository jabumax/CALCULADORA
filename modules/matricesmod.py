"""
Este archivo se encarga de la parte logica de matrices, incluido:
- Guardar las matrices revisadas
- Enviar las matrices solicitadas
- Calcular el resultado de las matrices
"""
import sympy
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)

class Matrix:
    """
    Clase Matrix
    Incluye el guardado de matrices, el envío de matrices solicitados y el cálculo de matrices
    """
    def __init__(self):
        self.matrices = {}
        self.funciones = {
            "det": sympy.det,
            "inv": lambda m: m.inv(),
            "trans": lambda m: m.T,
            "rref": lambda m: m.rref()[0],
            "rango": lambda m: m.rank(),
            "traza": sympy.trace,
        }

        self.transformaciones = (
            standard_transformations + (implicit_multiplication_application, convert_xor)
        )

    def guardarmatriz(self, nombre, lista_filas):
        """
        Función que guarda las matrices enviadas
        :param nombre:
        :param lista_filas:
        :return:
        """
        nombre = nombre.strip().upper()
        if not nombre.isalpha():
            raise ValueError("El nombre de la matriz debe ser una letra")

        matrizParseada = []
        for fila in lista_filas:
            fila_convertida = [
                parse_expr(str(celda).strip() or "0", transformations=standard_transformations)
                for celda in fila
            ]
            matrizParseada.append(fila_convertida)

        matriz_sympy = sympy.Matrix(matrizParseada)
        self.matrices[nombre] = matriz_sympy
        # Devolvemos el prefijo y el objeto Matrix de SymPy
        return (f"{nombre} =", matriz_sympy)

    def eliminarmatriz(self, nombre):
        """
        Elimina la matriz solicitada
        :param nombre: El nombre de la matriz
        :return: None
        """
        if nombre in self.matrices:
            del self.matrices[nombre]

    def calcular(self, comando_str):
        """
        La función que calcula el resultado de las matrices
        :param comando_str: string de la acción a realizar
        :return: None
        """
        expresion = comando_str.replace("=", "").strip()
        if not expresion:
            return ("", "")

        entornoLocal = {}
        entornoLocal.update(self.matrices)
        entornoLocal.update(self.funciones)

        resultado = parse_expr(
            expresion,
            local_dict=entornoLocal,
            transformations=standard_transformations
        )

        prefijo = f"\\mathrm{{{expresion}}} =" if "=" in comando_str else ""
        return (prefijo, resultado)