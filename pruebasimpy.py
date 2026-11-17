from sympy import *

x = symbols("x")

expr = x + 1
expr.subs(x, 2)
print(expr.subs(x, 2))