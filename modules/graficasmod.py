"""
Este archivo se encarga de la lógica matemática y evaluación de funciones para gráficas, incluido:
- Parsear expresiones matemáticas en texto a formato simbólico de SymPy
- Almacenar y gestionar en memoria las funciones activas (f, g, h, ...)
- Generar puntos y mallas numéricas para graficar curvas 2D y superficies 3D
- Calcular puntos reales de intersección entre dos funciones
"""
import numpy as np
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)


class GraficasModule:
    """
    Clase GraficasModule encargada del procesamiento simbólico y numérico de funciones
    Incluye el diccionario de memoria de funciones activas, el parser de expresiones,
    la evaluación vectorizada con NumPy y el cálculo de intersecciones
    """
    def __init__(self):
        self.x, self.y = sp.symbols("x y")
        # Memoria de funciones agregadas: {"f": expr_sympy, "g": expr_sympy, ...}
        self.funciones = {}
        self.nombres_disponibles = ["f", "g", "h", "p", "q", "r"]

        self.transformaciones = (
            standard_transformations + (implicit_multiplication_application, convert_xor)
        )

    def _siguiente_nombre(self):
        """
        Función interna que busca la primera letra disponible para nombrar una nueva función
        :return: string con el nombre asignado (ej. "f", "g" o "f_7")
        """
        for letra in self.nombres_disponibles:
            if letra not in self.funciones:
                return letra
        return f"f_{len(self.funciones) + 1}"

    def parsear_funcion(self, texto_str):
        """
        Función que convierte una cadena de texto en una expresión simbólica de SymPy,
         permitiendo referencias a funciones ya guardadas (ej. '2x^2 + sin(x)' o 'f + g')
        :param texto_str: string con la expresión matemática ingresada por el usuario
        :return: expresión simbólica de SymPy
        """
        limpio = texto_str.strip()
        if "=" in limpio:
            # Permite que el usuario escriba "y = x^2" o "f(x) = x^2"
            limpio = limpio.split("=", 1)[1].strip()

        # Permite referenciar funciones ya guardadas (ej. "f + g" o "2*f - g")
        entorno = {"x": self.x, "y": self.y}
        entorno.update(self.funciones)

        return parse_expr(limpio, local_dict=entorno, transformations=self.transformaciones)

    def agregar_funcion(self, texto_str, nombre=None):
        """
        Función que parsea y guarda una función en la memoria activa
        :param texto_str: string con la expresión matemática a guardar
        :param nombre: string opcional con la letra asignada a la función
        :return: tupla (nombre, expr) con el identificador y la expresión de SymPy
        """
        expr = self.parsear_funcion(texto_str)
        if not nombre:
            nombre = self._siguiente_nombre()
        self.funciones[nombre] = expr
        return nombre, expr

    def eliminar_funcion(self, nombre):
        """
        Función que elimina una función específica del diccionario de memoria
        :param nombre: string con el nombre de la función a eliminar
        :return: None
        """
        if nombre in self.funciones:
            del self.funciones[nombre]

    def limpiar_funciones(self):
        """
        Función que vacía todas las funciones almacenadas en memoria
        :return: None
        """
        self.funciones.clear()

    def evaluar_2d(self, expr, x_min=-10, x_max=10, puntos=600):
        """
        Función que genera los arreglos numéricos (X, Y) evaluables para graficar en 2D
        :param expr: expresión simbólica de SymPy en función de x
        :param x_min: float con el límite inferior del eje X
        :param x_max: float con el límite superior del eje X
        :param puntos: int con la cantidad de puntos a evaluar
        :return: tupla (xs, ys) con arreglos de NumPy para Matplotlib
        """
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
        """
        Función que genera las mallas tridimensionales (X, Y, Z) para superficies f(x, y)
        :param expr: expresión simbólica de SymPy en función de x e y
        :param rango: float con el límite simétrico para los ejes X e Y
        :param puntos: int con la resolución de la malla por eje
        :return: tupla (X, Y, Z) con mallas 2D de NumPy
        """
        eje = np.linspace(-rango, rango, puntos)
        X, Y = np.meshgrid(eje, eje)
        f_num = sp.lambdify((self.x, self.y), expr, modules=["numpy"])
        Z = f_num(X, Y)

        # Si la función es constante (ej. z = 3), rellena toda la malla Z con ese valor
        if np.ndim(Z) == 0:
            Z = np.full_like(X, float(Z))
        return X, Y, Z

    def calcular_intersecciones(self, nombre1, nombre2, x_min=-10, x_max=10):
        """
        Función que calcula los puntos reales (x, y) donde se cruzan dos funciones guardadas
         dentro del intervalo [x_min, x_max]
        :param nombre1: string con el nombre de la primera función (ej. "f")
        :param nombre2: string con el nombre de la segunda función (ej. "g")
        :param x_min: float con el límite inferior de búsqueda en X
        :param x_max: float con el límite superior de búsqueda en X
        :return: lista de tuplas [(x1, y1), (x2, y2), ...] redondeadas a 3 decimales
        """
        if nombre1 not in self.funciones or nombre2 not in self.funciones:
            raise ValueError("Debes tener al menos dos funciones guardadas.")

        f1 = self.funciones[nombre1]
        f2 = self.funciones[nombre2]
        # Iguala ambas expresiones y despeja las soluciones para x
        soluciones_x = sp.solve(sp.Eq(f1, f2), self.x)

        puntos = []
        for sx in soluciones_x:
            if sx.is_real:
                val_x = float(sx.evalf())
                if x_min <= val_x <= x_max:
                    val_y = float(f1.subs(self.x, sx).evalf())
                    puntos.append((round(val_x, 3), round(val_y, 3)))
        return puntos