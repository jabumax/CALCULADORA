import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)


class LimitesModule:
    def __init__(self):
        self.transformaciones = (
            standard_transformations + (implicit_multiplication_application, convert_xor)
        )

    def _parsear_valor(self, texto, entorno=None):
        limpio = texto.strip()
        if limpio.lower() in ["inf", "+inf", "infinito"]:
            return sp.oo
        if limpio.lower() in ["-inf", "-infinito"]:
            return -sp.oo
        return parse_expr(limpio, local_dict=entorno or {}, transformations=self.transformaciones)

    def calcular_limite(self, funcion_str, variable_str="x", tiende_a_str="0", direccion="+-"):
        var = sp.Symbol(variable_str.strip() or "x")
        entorno = {str(var): var, "oo": sp.oo}

        f = self._parsear_valor(funcion_str, entorno)
        punto = self._parsear_valor(tiende_a_str, entorno)

        f_latex = sp.latex(f)
        p_latex = sp.latex(punto)
        v_latex = sp.latex(var)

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

        else:
            res = sp.limit(f, var, punto, dir=direccion)
            signo = "+" if direccion == "+" else "-"
            ecuacion_latex = f"\\lim_{{{v_latex} \\to {p_latex}^{{{signo}}}}} \\left({f_latex}\\right) = {sp.latex(res)}"
            estado = "\\text{Límite lateral calculado}"
            return [ecuacion_latex, estado], f, var, punto, res