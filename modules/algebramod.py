import sympy
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)

class AlgebraModule(input):

    transformaciones = (
        standard_transformations + (implicit_multiplication_application, convert_xor)
    )

    def normal(input):
        print("normal")

    def simplify(input):

        parse_expr(input, transformations=transformaciones)

    def despejar(input):
        print("despejar")

    def factorizar(input):
        print("factorizar")

    def notable(input):
        print("notable")
