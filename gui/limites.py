import io
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from PIL import Image
import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from modules.limitesmod import LimitesModule


class Limites(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.lim_mod = LimitesModule()

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_columnconfigure(0, weight=1)

        # ========================================================
        # 1. ÁREA DE RESULTADO LATEX + GRÁFICA DE COMPORTAMIENTO
        # ========================================================
        self.frame_superior = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_superior.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="nsew")
        self.frame_superior.grid_rowconfigure(0, weight=1)
        self.frame_superior.grid_columnconfigure(0, weight=1)
        self.frame_superior.grid_columnconfigure(1, weight=1)

        # Panel izquierdo: Resultado LaTeX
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

        # Panel derecho: Gráfica del límite
        self.frame_grafica = ctk.CTkFrame(self.frame_superior, corner_radius=15)
        self.frame_grafica.grid(row=0, column=1, padx=(5, 0), sticky="nsew")
        self.frame_grafica.grid_rowconfigure(0, weight=1)
        self.frame_grafica.grid_columnconfigure(0, weight=1)

        self.figura = plt.Figure(figsize=(5, 3.5), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figura, master=self.frame_grafica)
        self.canvas.get_tk_widget().grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self._limpiar_ejes()

        # ========================================================
        # 2. BARRA DE ENTRADA (FUNCIÓN, VARIABLE, TIENDE A, LADO)
        # ========================================================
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

        # ========================================================
        # 3. BOTONERA RÁPIDA
        # ========================================================
        self.frame_buttons = ctk.CTkFrame(self, corner_radius=15)
        self.frame_buttons.grid(row=2, column=0, padx=15, pady=(5, 15))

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
        widget = self.focus_get()
        if widget == self.entry_tiende:
            self.entry_tiende.insert("insert", simbolo)
        else:
            self.entry_funcion.insert("insert", simbolo)
            self.entry_funcion.focus()

    def _limpiar_ejes(self):
        self.ax.clear()
        self.ax.axhline(0, color="black", linewidth=0.8)
        self.ax.axvline(0, color="black", linewidth=0.8)
        self.ax.grid(True, linestyle="--", alpha=0.5)
        self.canvas.draw()

    def calcular_ui(self, event=None):
        func_txt = self.entry_funcion.get()
        var_txt = self.entry_var.get()
        tiende_txt = self.entry_tiende.get()
        direccion = self.combo_dir.get()

        if not func_txt.strip():
            return

        try:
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
        self.ax.clear()
        self.ax.axhline(0, color="black", linewidth=0.8)
        self.ax.axvline(0, color="black", linewidth=0.8)
        self.ax.grid(True, linestyle="--", alpha=0.5)

        if len(f.free_symbols) > 1:
            self.canvas.draw()
            return

        f_num = sp.lambdify(var, f, modules=["numpy"])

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
            ys[np.abs(ys) > 1e3] = np.nan

        self.ax.plot(xs, ys, color="#1f77b4", linewidth=2, label=f"f({var})")

        if punto.is_finite and res.is_finite:
            cx, cy = float(punto.evalf()), float(res.evalf())
            self.ax.scatter([cx], [cy], color="#d62728", zorder=5, s=60, label=f"Límite ({cx:g}, {cy:g})")

        self.ax.legend(loc="best")
        self.canvas.draw()

    def renderizar_latex(self, lineas_latex, tamano_fuente=17):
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