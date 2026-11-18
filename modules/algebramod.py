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
        self.expresion = valor
        print("normal")

    def simplify(self, valor):
        print("simplify")
        #parse_expr(input, transformations=transformaciones)

    def despejar(self, valor):
        print("despejar")

    def factorizar(self, valor):
        print("factorizar")

    def notable(self, valor):
        print("notable")
