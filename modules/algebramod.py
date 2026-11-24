import sympy
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)

class AlgebraModule:

    def __init__(self):

        self.expresion = ""
        self.transformaciones = (
            standard_transformations + (implicit_multiplication_application, convert_xor)
        )

    def normal(self, valor):
        try:
            if "=" in valor:
                expresion_leftSTR, expresion_rightSTR = valor.split("=")

                self.expresion_left = parse_expr(expresion_leftSTR, transformations=self.transformaciones)
                self.expresion_right = parse_expr(expresion_rightSTR, transformations=self.transformaciones)

                self.expresion = sympy.Eq(self.expresion_left, self.expresion_right)
            else:
                self.expresion = parse_expr(valor, transformations=self.transformaciones)
            return sympy.latex(self.expresion)
        except:
            return "None"

    def simplify(self, valor):
        try:
            if "=" in valor:
                expresion_leftSTR, expresion_rightSTR = valor.split("=")

                self.expresion_left = parse_expr(expresion_leftSTR, transformations=self.transformaciones)
                self.expresion_right = parse_expr(expresion_rightSTR, transformations=self.transformaciones)

                self.expresion = sympy.Eq(self.expresion_left, self.expresion_right)
            else:
                self.expresion = parse_expr(valor, transformations=self.transformaciones)
            return sympy.latex(sympy.simplify(self.expresion))
        except:
            return "None"

    def despejar(self, valor, variable = "x"):
        izqString, derString = valor.split("=")

        izq = parse_expr(izqString, transformations=self.transformaciones)
        der = parse_expr(derString, transformations=self.transformaciones)

        ecuacion = sympy.Eq(izq, der)
        var = sympy.Symbol(variable.strip())

        solucion = sympy.solve(ecuacion, var)

        #Ayuda de IA
        if len(solucion) == 1:
            return f"{sympy.latex(var)} = {sympy.latex(solucion[0])}"

            # Si hay varias soluciones (ej. cuadrática), devuelve "x_1 = -2, \quad x_2 = 2"
        elif len(solucion) > 1:
            partes = [f"{sympy.latex(var)}_{{{i + 1}}} = {sympy.latex(sol)}" for i, sol in enumerate(solucion)]
            return ", \\quad ".join(partes)

        else:
            return "\\text{Sin solución}"

    def factorizar(self, valor):
        try:
            if "=" in valor:
                expresion_leftSTR, expresion_rightSTR = valor.split("=")

                self.expresion_left = parse_expr(expresion_leftSTR, transformations=self.transformaciones)
                self.expresion_right = parse_expr(expresion_rightSTR, transformations=self.transformaciones)

                self.expresion = sympy.Eq(self.expresion_left, self.expresion_right)
            else:
                self.expresion = parse_expr(valor, transformations=self.transformaciones)
            return sympy.latex(sympy.factor(self.expresion))
        except:
            return "None"

    def notable(self, valor):
       print("notable")
