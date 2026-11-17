from sympy import *

x = symbols("x")
y = symbols("y")

input = 5*x - y - 4*14 - 15

print(simplify(input))

expr = x + 1
expr.subs(x, 2)
print(expr.subs(x, 2))