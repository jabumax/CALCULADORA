import numpy as np
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)


class GraficasModule:
    def __init__(self):
        self.x, self.y = sp.symbols("x y")
        # Memoria de funciones agregadas: {"f": expr_sympy, "g": expr_sympy, ...}
        self.funciones = {}
        self.nombres_disponibles = ["f", "g", "h", "p", "q", "r"]

        self.transformaciones = (
            standard_transformations + (implicit_multiplication_application, convert_xor)
        )

    def _siguiente_nombre(self):
        for letra in self.nombres_disponibles:
            if letra not in self.funciones:
                return letra
        return f"f_{len(self.funciones) + 1}"

    def parsear_funcion(self, texto_str):
        """Convierte texto como '2x^2 + sin(x)' o 'f + g' a expresión de SymPy."""
        limpio = texto_str.strip()
        if "=" in limpio:
            # Permite que el usuario escriba "y = x^2" o "f(x) = x^2"
            limpio = limpio.split("=", 1)[1].strip()

        # Permite referenciar funciones ya guardadas (ej. "f + g" o "2*f - g")
        entorno = {"x": self.x, "y": self.y}
        entorno.update(self.funciones)

        return parse_expr(limpio, local_dict=entorno, transformations=self.transformaciones)

    def agregar_funcion(self, texto_str, nombre=None):
        """Guarda una función en la lista activa y devuelve su nombre y expresión."""
        expr = self.parsear_funcion(texto_str)
        if not nombre:
            nombre = self._siguiente_nombre()
        self.funciones[nombre] = expr
        return nombre, expr

    def eliminar_funcion(self, nombre):
        if nombre in self.funciones:
            del self.funciones[nombre]

    def limpiar_funciones(self):
        self.funciones.clear()

    def evaluar_2d(self, expr, x_min=-10, x_max=10, puntos=600):
        """Genera arreglos (X, Y) evaluables para Matplotlib en 2D."""
        xs = np.linspace(x_min, x_max, puntos)
        f_num = sp.lambdify(self.x, expr, modules=["numpy"])
        ys = f_num(xs)

        # Si la función es constante (ej. f(x) = 5), expandimos ys al tamaño de xs
        if np.ndim(ys) == 0:
            ys = np.full_like(xs, float(ys))
        else:
            ys = np.array(ys, dtype=float)
            # Evita líneas verticales infinitas en asíntotas (ej. 1/x o tan(x))
            ys[np.abs(ys) > 1e4] = np.nan

        return xs, ys

    def evaluar_3d(self, expr, rango=5, puntos=60):
        """Genera mallas (X, Y, Z) para superficies 3D f(x, y)."""
        eje = np.linspace(-rango, rango, puntos)
        X, Y = np.meshgrid(eje, eje)
        f_num = sp.lambdify((self.x, self.y), expr, modules=["numpy"])
        Z = f_num(X, Y)

        if np.ndim(Z) == 0:
            Z = np.full_like(X, float(Z))
        return X, Y, Z

    def calcular_intersecciones(self, nombre1, nombre2, x_min=-10, x_max=10):
        """Encuentra puntos (x, y) reales donde se cruzan dos funciones guardadas."""
        if nombre1 not in self.funciones or nombre2 not in self.funciones:
            raise ValueError("Debes tener al menos dos funciones guardadas.")

        f1 = self.funciones[nombre1]
        f2 = self.funciones[nombre2]
        soluciones_x = sp.solve(sp.Eq(f1, f2), self.x)

        puntos = []
        for sx in soluciones_x:
            if sx.is_real:
                val_x = float(sx.evalf())
                if x_min <= val_x <= x_max:
                    val_y = float(f1.subs(self.x, sx).evalf())
                    puntos.append((round(val_x, 3), round(val_y, 3)))
        return puntos