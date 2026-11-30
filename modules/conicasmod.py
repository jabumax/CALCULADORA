import numpy as np
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)


class ConicasModule:
    def __init__(self):
        self.x, self.y = sp.symbols("x y", real=True)
        self.transformaciones = (
            standard_transformations + (implicit_multiplication_application, convert_xor)
        )

    def analizar_conica(self, ecuacion_str):
        """
        Analiza una ecuación de segundo grado en x, y.
        Devuelve un diccionario con: tipo, propiedades_latex, expr_implicita y puntos clave.
        """
        limpio = ecuacion_str.strip()
        if "=" in limpio:
            izq_s, der_s = limpio.split("=", 1)
            izq = parse_expr(izq_s, local_dict={"x": self.x, "y": self.y}, transformations=self.transformaciones)
            der = parse_expr(der_s, local_dict={"x": self.x, "y": self.y}, transformations=self.transformaciones)
            expr = sp.expand(izq - der)
        else:
            expr = sp.expand(parse_expr(limpio, local_dict={"x": self.x, "y": self.y}, transformations=self.transformaciones))

        poly = sp.Poly(expr, self.x, self.y)
        if poly.total_degree() != 2:
            raise ValueError("La ecuación debe ser de segundo grado en x y/o y.")

        A = poly.coeff_monomial(self.x**2)
        B = poly.coeff_monomial(self.x * self.y)
        C = poly.coeff_monomial(self.y**2)
        D = poly.coeff_monomial(self.x)
        E = poly.coeff_monomial(self.y)
        F = poly.coeff_monomial(1)

        discriminante = sp.simplify(B**2 - 4 * A * C)

        # Clasificación por discriminante B^2 - 4AC
        if discriminante < 0:
            tipo = "Circunferencia" if (A == C and B == 0) else "Elipse"
        elif discriminante == 0:
            tipo = "Parábola"
        else:
            tipo = "Hipérbola"

        detalles = [f"\\mathbf{{Cónica: {tipo}}}", f"\\text{{Ecuación: }} {sp.latex(sp.Eq(expr, 0))}"]
        puntos_clave = {}

        # Cálculo de centro / vértice, focos y parámetros cuando B == 0 (ejes paralelos a X/Y)
        if B == 0:
            if tipo in ["Circunferencia", "Elipse", "Hipérbola"] and A != 0 and C != 0:
                h = sp.simplify(-D / (2 * A))
                k = sp.simplify(-E / (2 * C))
                rhs = sp.simplify(-F + A * h**2 + C * k**2)
                puntos_clave["centro"] = (float(h), float(k))
                detalles.append(f"\\text{{Centro: }} C\\left({sp.latex(h)}, \\; {sp.latex(k)}\\right)")

                if rhs != 0:
                    denom_x = sp.simplify(rhs / A)
                    denom_y = sp.simplify(rhs / C)

                    if tipo == "Circunferencia" and denom_x > 0:
                        r = sp.simplify(sp.sqrt(denom_x))
                        detalles.append(f"\\text{{Radio: }} r = {sp.latex(r)}")

                    elif tipo == "Elipse" and denom_x > 0 and denom_y > 0:
                        if denom_x >= denom_y:
                            a, b = sp.sqrt(denom_x), sp.sqrt(denom_y)
                            c_foco = sp.simplify(sp.sqrt(a**2 - b**2))
                            focos = [(h - c_foco, k), (h + c_foco, k)]
                        else:
                            a, b = sp.sqrt(denom_y), sp.sqrt(denom_x)
                            c_foco = sp.simplify(sp.sqrt(a**2 - b**2))
                            focos = [(h, k - c_foco), (h, k + c_foco)]
                        e = sp.simplify(c_foco / a)
                        puntos_clave["focos"] = [(float(fx), float(fy)) for fx, fy in focos]
                        detalles.append(f"\\text{{Semiejes: }} a = {sp.latex(a)}, \\; b = {sp.latex(b)}, \\; e = {sp.latex(e)}")
                        detalles.append(f"\\text{{Focos: }} F_1({sp.latex(focos[0][0])}, {sp.latex(focos[0][1])}), \\; F_2({sp.latex(focos[1][0])}, {sp.latex(focos[1][1])})")

                    elif tipo == "Hipérbola":
                        if denom_x > 0 and denom_y < 0:
                            a, b = sp.sqrt(denom_x), sp.sqrt(-denom_y)
                            c_foco = sp.simplify(sp.sqrt(a**2 + b**2))
                            focos = [(h - c_foco, k), (h + c_foco, k)]
                        elif denom_y > 0 and denom_x < 0:
                            a, b = sp.sqrt(denom_y), sp.sqrt(-denom_x)
                            c_foco = sp.simplify(sp.sqrt(a**2 + b**2))
                            focos = [(h, k - c_foco), (h, k + c_foco)]
                        else:
                            focos = []
                        if focos:
                            e = sp.simplify(c_foco / a)
                            puntos_clave["focos"] = [(float(fx), float(fy)) for fx, fy in focos]
                            detalles.append(f"\\text{{Semiejes: }} a = {sp.latex(a)}, \\; b = {sp.latex(b)}, \\; e = {sp.latex(e)}")
                            detalles.append(f"\\text{{Focos: }} F_1({sp.latex(focos[0][0])}, {sp.latex(focos[0][1])}), \\; F_2({sp.latex(focos[1][0])}, {sp.latex(focos[1][1])})")

            elif tipo == "Parábola":
                if A != 0 and C == 0 and E != 0:
                    # Vertical: A x^2 + D x + E y + F = 0
                    h = sp.simplify(-D / (2 * A))
                    k = sp.simplify((-F + A * h**2) / E)
                    p = sp.simplify(-E / (4 * A))
                    foco = (h, sp.simplify(k + p))
                    directriz = sp.simplify(k - p)
                    puntos_clave["vertice"] = (float(h), float(k))
                    puntos_clave["focos"] = [(float(foco[0]), float(foco[1]))]
                    detalles.append(f"\\text{{Vértice: }} V({sp.latex(h)}, {sp.latex(k)})")
                    detalles.append(f"\\text{{Foco: }} F({sp.latex(foco[0])}, {sp.latex(foco[1])}) \\quad | \\quad \\text{{Directriz: }} y = {sp.latex(directriz)}")

                elif C != 0 and A == 0 and D != 0:
                    # Horizontal: C y^2 + D x + E y + F = 0
                    k = sp.simplify(-E / (2 * C))
                    h = sp.simplify((-F + C * k**2) / D)
                    p = sp.simplify(-D / (4 * C))
                    foco = (sp.simplify(h + p), k)
                    directriz = sp.simplify(h - p)
                    puntos_clave["vertice"] = (float(h), float(k))
                    puntos_clave["focos"] = [(float(foco[0]), float(foco[1]))]
                    detalles.append(f"\\text{{Vértice: }} V({sp.latex(h)}, {sp.latex(k)})")
                    detalles.append(f"\\text{{Foco: }} F({sp.latex(foco[0])}, {sp.latex(foco[1])}) \\quad | \\quad \\text{{Directriz: }} x = {sp.latex(directriz)}")

        return {
            "tipo": tipo,
            "lineas_latex": detalles,  # <-- Ahora devolvemos la lista de líneas
            "expr": expr,
            "puntos": puntos_clave
        }

    def evaluar_malla_2d(self, expr, rango=12, puntos=400):
        """Genera malla (X, Y, Z) para trazar la curva implícita f(x, y) = 0 con contour."""
        eje = np.linspace(-rango, rango, puntos)
        X, Y = np.meshgrid(eje, eje)
        f_num = sp.lambdify((self.x, self.y), expr, modules=["numpy"])
        Z = f_num(X, Y)
        if np.ndim(Z) == 0:
            Z = np.full_like(X, float(Z))
        return X, Y, Z