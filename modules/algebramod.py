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
            self.expresion = valor
            self.parsed_expresion = parse_expr(self.expresion, transformations=self.transformaciones)
            print(self.parsed_expresion)
            return self.parsed_expresion
        except:
            print("mala escritura")

    def simplify(self, valor):
        try:
            self.expresion = valor
            self.parsed_expresion = parse_expr(self.expresion, transformations=self.transformaciones)
            print(self.parsed_expresion)
            return simplify(self.parsed_expresion)
        except:
            print("mala escritura")

    def despejar(self, valor):
        print("despejar")

    def factorizar(self, valor):
        print("factorizar")

    def notable(self, valor):
       print("notable")
