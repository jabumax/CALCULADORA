"""
Este archivo se encarga de la lógica matemática y simbólica para el cálculo de límites, incluido:
- Parsear expresiones matemáticas y valores especiales como infinito (+inf, -inf, oo)
- Calcular límites bilaterales evaluando la igualdad de los límites laterales (L- y L+)
- Calcular límites laterales unilaterales por la izquierda (-) o por la derecha (+)
- Formatear la ecuación del límite y su estado de existencia en formato LaTeX
"""
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)


class LimitesModule:
    """
    Clase LimitesModule encargada del procesamiento simbólico de límites con SymPy
    Incluye la configuración de transformaciones de sintaxis, el parseo de infinito
    y la evaluación de límites bilaterales y laterales en formato LaTeX
    """
    def __init__(self):
        self.transformaciones = (
            standard_transformations + (implicit_multiplication_application, convert_xor)
        )

    def _parsear_valor(self, texto, entorno=None):
        """
        Función interna que convierte una cadena de texto en una expresión de SymPy,
         reconociendo palabras clave para infinito positivo y negativo
        :param texto: string con la función o el valor numérico al que tiende la variable
        :param entorno: diccionario opcional con los símbolos matemáticos activos
        :return: expresión o símbolo de SymPy (incluyendo sp.oo y -sp.oo)
        """
        limpio = texto.strip()
        if limpio.lower() in ["inf", "+inf", "infinito"]:
            return sp.oo
        if limpio.lower() in ["-inf", "-infinito"]:
            return -sp.oo
        return parse_expr(limpio, local_dict=entorno or {}, transformations=self.transformaciones)

    def calcular_limite(self, funcion_str, variable_str="x", tiende_a_str="0", direccion="+-"):
        """
        Función que calcula el límite de una función cuando una variable tiende a un punto dado,
         ya sea de forma bilateral (+-) o lateral (+ / -)
        :param funcion_str: string con la expresión matemática de la función f(x)
        :param variable_str: string con el nombre de la variable (por defecto "x")
        :param tiende_a_str: string con el punto de tendencia (ej. "0", "2", "oo", "-inf")
        :param direccion: string con la dirección del límite ("+-", "+" o "-")
        :return: tupla ([ecuacion_latex, estado], f, var, punto, resultado)
        """
        var = sp.Symbol(variable_str.strip() or "x")
        entorno = {str(var): var, "oo": sp.oo}

        f = self._parsear_valor(funcion_str, entorno)
        punto = self._parsear_valor(tiende_a_str, entorno)

        f_latex = sp.latex(f)
        p_latex = sp.latex(punto)
        v_latex = sp.latex(var)

        # Caso 1: Límite bilateral (evalúa límites por izquierda y derecha para verificar existencia)
        if direccion == "+-":
            lim_izq = sp.limit(f, var, punto, dir="-")
            lim_der = sp.limit(f, var, punto, dir="+")

            if lim_izq == lim_der:
                resultado = lim_der
                res_latex = sp.latex(resultado)
                estado = "\\text{Existe (límites laterales iguales)}"
            else:
                resultado = sp.nan
                res_latex = "\\nexists"
                estado = f"\\text{{No existe }} (L^- = {sp.latex(lim_izq)}, \\; L^+ = {sp.latex(lim_der)})"

            ecuacion_latex = f"\\lim_{{{v_latex} \\to {p_latex}}} \\left({f_latex}\\right) = {res_latex}"
            return [ecuacion_latex, estado], f, var, punto, resultado

        # Caso 2: Límite lateral unilateral (+ o -)
        else:
            res = sp.limit(f, var, punto, dir=direccion)
            signo = "+" if direccion == "+" else "-"
            ecuacion_latex = f"\\lim_{{{v_latex} \\to {p_latex}^{{{signo}}}}} \\left({f_latex}\\right) = {sp.latex(res)}"
            estado = "\\text{Límite lateral calculado}"
            return [ecuacion_latex, estado], f, var, punto, res