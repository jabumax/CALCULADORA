"""
MÓDULO DE LA LOGICA DE ALGEBRA

Este archivo se encarga de tomar los datos metidos en la pagina de Algebra
hacer los calculos y regresar un valor
"""
import sympy
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)

class AlgebraModule:
    """
    Clase de Algebra

    Inicializa la clase de Algebra y junta todas las funciones utilizadas para los calculos
    """
    def __init__(self):

        #Inicializa la variable como string para su uso posterior
        self.expresion = ""
        #Crea un estandar para que sympy pueda entender los valores metidos
        self.transformaciones = (
            standard_transformations + (implicit_multiplication_application, convert_xor)
        )

    def normal(self, valor):
        """
        Se encarga de tomar los valores puestos en "normal"
        para su simple evaluación
        :param valor: Expresión matemática metida, en formato string
        :return: Regresa la expresion ya procesada en Latex
        """
        try:
            if "=" in valor:
                """Si la expresión contiene un igual, lo divide en dos para juntarlos en el formato de sympy"""
                expresion_leftSTR, expresion_rightSTR = valor.split("=")

                self.expresion_left = parse_expr(expresion_leftSTR, transformations=self.transformaciones)
                self.expresion_right = parse_expr(expresion_rightSTR, transformations=self.transformaciones)

                self.expresion = sympy.Eq(self.expresion_left, self.expresion_right)
            else:
                self.expresion = parse_expr(valor, transformations=self.transformaciones)
            return sympy.latex(self.expresion)
        except:
            #Si encuentra un error devuelve "None"
            return "None"

    def simplify(self, valor):
        """
        La funcion se encarga de simplicar las expresiones ingresadas
        :param valor: Expresión matemática ingresada en el formato de simplificar
        :return: Regresa el valor simplificado en Latex
        """
        try:
            if "=" in valor:
                #Si la expresión ingresada tiene un =, lo divide para juntarlo en el formato de sympy
                expresion_leftSTR, expresion_rightSTR = valor.split("=")

                self.expresion_left = parse_expr(expresion_leftSTR, transformations=self.transformaciones)
                self.expresion_right = parse_expr(expresion_rightSTR, transformations=self.transformaciones)

                self.expresion = sympy.Eq(self.expresion_left, self.expresion_right)
            else:
                self.expresion = parse_expr(valor, transformations=self.transformaciones)
            return sympy.latex(sympy.simplify(self.expresion))
        except:
            #Si encuentra un error se regresa "None"
            return "None"

    def despejar(self, valor, variable = "x"):
        """
        La función se encarga de despejar una ecuacion ingresada, se puede especificar la variable
        a despejar
        :param valor: La ecuacion ingresada por el usuario
        :param variable: por defecto variable x
        :return: Regresa el resultado despejado en Latex
        """
        #Separa los valores del lado izquierdo y derecho
        izqString, derString = valor.split("=")
        #Aplica las reglas y modifica los valores para el entendimiento de sympy
        izq = parse_expr(izqString, transformations=self.transformaciones)
        der = parse_expr(derString, transformations=self.transformaciones)

        #Une de nuevo los dos lados de la ecuacion
        ecuacion = sympy.Eq(izq, der)
        #Consigue la variable al ingresar el formato "x+y²=3, y"
        var = sympy.Symbol(variable.strip())

        solucion = sympy.solve(ecuacion, var)

        #Ayuda de IA
        #len regresa el numero de items en un objeto
        if len(solucion) == 1:
            return f"{sympy.latex(var)} = {sympy.latex(solucion[0])}"

            # Si hay varias soluciones (ej. cuadrática), devuelve "x_1 = -2, \quad x_2 = 2"
        elif len(solucion) > 1:
            partes = [f"{sympy.latex(var)}_{{{i + 1}}} = {sympy.latex(sol)}" for i, sol in enumerate(solucion)]
            return ", \\quad ".join(partes)

            # Si no hay una forma de despeje regresa "Sin solucion"
        else:
            return "\\text{Sin solución}"

    def factorizar(self, valor):
        """
        La funcion se encarga de factorizar las expresiones ingresadas
        :param valor: Expresión matemática ingresada en el formato de factorizar
        :return: Regresa el valor factorizado en Latex
        """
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
