"""
Este archivo se encarga de la parte gráfica para el cálculo de límites, incluido:
- Ingresar la función f(x), la variable, el valor al que tiende y la dirección (+-, +, -)
- Insertar símbolos y funciones matemáticas mediante una botonera rápida
- Mostrar la ecuación del límite y su estado de existencia en formato LaTeX
- Graficar el comportamiento de la función alrededor del punto de tendencia
"""
import io
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from PIL import Image
import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from modules.limitesmod import LimitesModule


class Limites(ctk.CTkFrame):
    """
    Clase Limites que hereda de ctk.CTkFrame (encargada de estructurar la vista del módulo)
    Incluye el panel superior dividido (resultado en LaTeX y gráfica de comportamiento),
    la barra de entrada con selector de dirección y la botonera de símbolos rápidos
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.lim_mod = LimitesModule()

        # Configuración general de la rejilla: superior (resultados) | entrada | botones
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_columnconfigure(0, weight=1)

        # Panel superior: resultado en LaTeX (izquierda) y gráfica (derecha)
        self.frame_superior = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_superior.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="nsew")
        self.frame_superior.grid_rowconfigure(0, weight=1)
        self.frame_superior.grid_columnconfigure(0, weight=1)
        self.frame_superior.grid_columnconfigure(1, weight=1)

        # Izquierda: contenedor del resultado en LaTeX
        self.frame_salida = ctk.CTkFrame(self.frame_superior, corner_radius=15)
        self.frame_salida.grid(row=0, column=0, padx=(0, 5), sticky="nsew")
        self.frame_salida.grid_rowconfigure(0, weight=1)
        self.frame_salida.grid_columnconfigure(0, weight=1)

        self.label_salida = ctk.CTkLabel(
            self.frame_salida,
            text="Ingresa una función y el valor al que tiende la variable.",
            font=ctk.CTkFont(size=15)
        )
        self.label_salida.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        # Derecha: lienzo de Matplotlib para graficar el entorno del límite
        self.frame_grafica = ctk.CTkFrame(self.frame_superior, corner_radius=15)
        self.frame_grafica.grid(row=0, column=1, padx=(5, 0), sticky="nsew")
        self.frame_grafica.grid_rowconfigure(0, weight=1)
        self.frame_grafica.grid_columnconfigure(0, weight=1)

        self.figura = plt.Figure(figsize=(5, 3.5), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figura, master=self.frame_grafica)
        self.canvas.get_tk_widget().grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self._limpiar_ejes()

        # Barra central: entrada de función, variable, valor de tendencia y dirección
        self.frame_entrada = ctk.CTkFrame(self, corner_radius=15)
        self.frame_entrada.grid(row=1, column=0, padx=15, pady=5)

        ctk.CTkLabel(self.frame_entrada, text="f(x) =").grid(row=0, column=0, padx=(12, 4), pady=10)
        self.entry_funcion = ctk.CTkEntry(
            self.frame_entrada, width=320, placeholder_text="Ej: sin(x)/x  |  (x^2 - 4)/(x - 2)"
        )
        self.entry_funcion.grid(row=0, column=1, padx=4, pady=10)
        self.entry_funcion.bind("<Return>", self.calcular_ui)
        self.entry_funcion.bind("<KP_Enter>", self.calcular_ui)

        ctk.CTkLabel(self.frame_entrada, text="Var:").grid(row=0, column=2, padx=(8, 2))
        self.entry_var = ctk.CTkEntry(self.frame_entrada, width=45, justify="center")
        self.entry_var.insert(0, "x")
        self.entry_var.grid(row=0, column=3, padx=2)

        ctk.CTkLabel(self.frame_entrada, text="→").grid(row=0, column=4, padx=(6, 2))
        self.entry_tiende = ctk.CTkEntry(self.frame_entrada, width=70, justify="center", placeholder_text="0 / oo")
        self.entry_tiende.insert(0, "0")
        self.entry_tiende.grid(row=0, column=5, padx=2)
        self.entry_tiende.bind("<Return>", self.calcular_ui)

        self.combo_dir = ctk.CTkComboBox(
            self.frame_entrada, values=["+-", "+", "-"], width=65
        )
        self.combo_dir.set("+-")
        self.combo_dir.grid(row=0, column=6, padx=6)

        self.btn_calcular = ctk.CTkButton(
            self.frame_entrada, text="Calcular Límite", width=120, command=self.calcular_ui
        )
        self.btn_calcular.grid(row=0, column=7, padx=(4, 12), pady=10)

        # Panel inferior: botonera rápida de funciones y constantes
        self.frame_buttons = ctk.CTkFrame(self, corner_radius=15)
        self.frame_buttons.grid(row=2, column=0, padx=15, pady=(5, 15))

        # Loop de botones rápidos: (texto del botón, texto a insertar)
        botones = [
            ("x^2", "^2"), ("√( )", "sqrt("), ("sin( )", "sin("),
            ("cos( )", "cos("), ("tan( )", "tan("), ("ln( )", "log("),
            ("e^x", "exp("), ("π", "pi"), ("∞ (oo)", "oo")
        ]
        for idx, (txt, ins) in enumerate(botones):
            ctk.CTkButton(
                self.frame_buttons, text=txt, width=65,
                command=lambda s=ins: self._insertar(s)
            ).grid(row=0, column=idx, padx=4, pady=8)

    def _insertar(self, simbolo):
        """
        Función interna que inserta el símbolo seleccionado en el Entry activo
         (ya sea el campo de tendencia o el de la función)
        :param simbolo: string con el texto matemático a insertar
        :return: None
        """
        widget = self.focus_get()
        if widget == self.entry_tiende:
            self.entry_tiende.insert("insert", simbolo)
        else:
            self.entry_funcion.insert("insert", simbolo)
            self.entry_funcion.focus()

    def _limpiar_ejes(self):
        """
        Función interna que reinicia el lienzo de Matplotlib dibujando los ejes X/Y y cuadrícula
        :return: None
        """
        self.ax.clear()
        self.ax.axhline(0, color="black", linewidth=0.8)
        self.ax.axvline(0, color="black", linewidth=0.8)
        self.ax.grid(True, linestyle="--", alpha=0.5)
        self.canvas.draw()

    def calcular_ui(self, event=None):
        """
        Función que envía la función, variable, tendencia y dirección al backEnd,
         renderiza el resultado en LaTeX y actualiza la gráfica
        :return: None
        """
        func_txt = self.entry_funcion.get()
        var_txt = self.entry_var.get()
        tiende_txt = self.entry_tiende.get()
        direccion = self.combo_dir.get()

        if not func_txt.strip():
            return

        try:
            # Regresa las líneas en LaTeX, la función simbólica, variable, punto y resultado
            lineas_latex, f, var, punto, res = self.lim_mod.calcular_limite(
                func_txt, var_txt, tiende_txt, direccion
            )
            img = self.renderizar_latex(lineas_latex)
            self.label_salida.configure(image=img, text="")
            self.label_salida.image = img

            self._graficar_limite(f, var, punto, res)
        except Exception as e:
            self.label_salida.configure(image="", text=f"Error al calcular límite: {e}")

    def _graficar_limite(self, f, var, punto, res):
        """
        Función interna que evalúa numéricamente la función alrededor del punto de tendencia
         y marca el punto límite en la gráfica si ambos son finitos
        :param f: expresión simbólica de SymPy
        :param var: símbolo de la variable independiente
        :param punto: valor de SymPy al que tiende la variable
        :param res: valor numérico o simbólico del límite calculado
        :return: None
        """
        self.ax.clear()
        self.ax.axhline(0, color="black", linewidth=0.8)
        self.ax.axvline(0, color="black", linewidth=0.8)
        self.ax.grid(True, linestyle="--", alpha=0.5)

        # Si hay más de una variable simbólica no se grafica en 2D
        if len(f.free_symbols) > 1:
            self.canvas.draw()
            return

        f_num = sp.lambdify(var, f, modules=["numpy"])

        # Define el intervalo de graficación centrado en el punto o amplio si tiende a infinito
        if punto.is_finite:
            c = float(punto.evalf())
            xs = np.linspace(c - 5, c + 5, 500)
        else:
            xs = np.linspace(-20, 20, 500)

        ys = f_num(xs)
        if np.ndim(ys) == 0:
            ys = np.full_like(xs, float(ys))
        else:
            ys = np.array(ys, dtype=float)
            # Evita saltos verticales infinitos en asíntotas
            ys[np.abs(ys) > 1e3] = np.nan

        self.ax.plot(xs, ys, color="#1f77b4", linewidth=2, label=f"f({var})")

        # Marca el punto límite (x, L) en rojo si tanto el punto como el resultado son finitos
        if punto.is_finite and res.is_finite:
            cx, cy = float(punto.evalf()), float(res.evalf())
            self.ax.scatter([cx], [cy], color="#d62728", zorder=5, s=60, label=f"Límite ({cx:g}, {cy:g})")

        self.ax.legend(loc="best")
        self.canvas.draw()

    # Uso de IA
    def renderizar_latex(self, lineas_latex, tamano_fuente=17):
        """
        Función que convierte la ecuación del límite y su mensaje de estado en LaTeX
         a una imagen transparente compatible con CustomTkinter
        :param lineas_latex: lista de strings en formato LaTeX [ecuacion, estado]
        :param tamano_fuente: int con el tamaño de fuente principal
        :return: ctk.CTkImage con el resultado renderizado
        """
        fig, ax = plt.subplots(figsize=(5.5, 2.4), dpi=140)
        fig.patch.set_alpha(0.0)
        ax.axis("off")

        color_texto = "white" if ctk.get_appearance_mode() == "Dark" else "black"

        # Renderiza cada línea por separado para evitar errores de mathtext
        ax.text(0.5, 0.65, f"${lineas_latex[0]}$", fontsize=tamano_fuente, color=color_texto, ha="center", va="center")
        if len(lineas_latex) > 1:
            ax.text(0.5, 0.30, f"${lineas_latex[1]}$", fontsize=tamano_fuente - 4, color=color_texto, ha="center", va="center")

        buffer = io.BytesIO()
        plt.savefig(buffer, format="png", bbox_inches="tight", pad_inches=0.1, transparent=True)
        plt.close(fig)
        buffer.seek(0)

        imagen_pil = Image.open(buffer)
        return ctk.CTkImage(light_image=imagen_pil, dark_image=imagen_pil, size=imagen_pil.size)