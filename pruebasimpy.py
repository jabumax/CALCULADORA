import sympy
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)

transformaciones = (
    standard_transformations + (implicit_multiplication_application, convert_xor)
)

expr = input()
parser = parse_expr(expr, transformations=transformaciones)

print(parser)
