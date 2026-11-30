import io
import matplotlib.pyplot as plt
from PIL import Image
import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from modules.conicasmod import ConicasModule


class Conicas(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.con_mod = ConicasModule()

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_columnconfigure(0, weight=1)

        # ========================================================
        # 1. PANEL SUPERIOR: PROPIEDADES EN LATEX + GRÁFICA 2D
        # ========================================================
        self.frame_superior = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_superior.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="nsew")
        self.frame_superior.grid_rowconfigure(0, weight=1)
        self.frame_superior.grid_columnconfigure(0, weight=1)
        self.frame_superior.grid_columnconfigure(1, weight=1)

        # Izquierda: Propiedades geométricas
        self.frame_info = ctk.CTkFrame(self.frame_superior, corner_radius=15)
        self.frame_info.grid(row=0, column=0, padx=(0, 5), sticky="nsew")
        self.frame_info.grid_rowconfigure(0, weight=1)
        self.frame_info.grid_columnconfigure(0, weight=1)

        self.label_salida = ctk.CTkLabel(
            self.frame_info,
            text="Escribe la ecuación de una cónica abajo\nEj: (x - 1)^2 / 16 + (y + 2)^2 / 9 = 1",
            font=ctk.CTkFont(size=15)
        )
        self.label_salida.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        # Derecha: Plano cartesiano con Matplotlib
        self.frame_grafica = ctk.CTkFrame(self.frame_superior, corner_radius=15)
        self.frame_grafica.grid(row=0, column=1, padx=(5, 0), sticky="nsew")
        self.frame_grafica.grid_rowconfigure(0, weight=1)
        self.frame_grafica.grid_rowconfigure(1, weight=0)
        self.frame_grafica.grid_columnconfigure(0, weight=1)

        self.figura = plt.Figure(figsize=(5.5, 4), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figura, master=self.frame_grafica)
        self.canvas.get_tk_widget().grid(row=0, column=0, padx=10, pady=(10, 0), sticky="nsew")

        self.frame_toolbar = ctk.CTkFrame(self.frame_grafica, fg_color="transparent")
        self.frame_toolbar.grid(row=1, column=0, padx=10, pady=2, sticky="ew")
        self.toolbar = NavigationToolbar2Tk(self.canvas, self.frame_toolbar)
        self.toolbar.update()

        self._configurar_ejes()

        # ========================================================
        # 2. BARRA DE ENTRADA DE ECUACIÓN Y RANGO
        # ========================================================
        self.frame_entrada = ctk.CTkFrame(self, corner_radius=15)
        self.frame_entrada.grid(row=1, column=0, padx=15, pady=5)

        ctk.CTkLabel(self.frame_entrada, text="Ecuación:").grid(row=0, column=0, padx=(12, 5), pady=10)
        self.entry_ecuacion = ctk.CTkEntry(
            self.frame_entrada, width=420,
            placeholder_text="Ej: x^2 + y^2 = 25  |  y^2 - 8x = 0  |  x^2/9 - y^2/4 = 1"
        )
        self.entry_ecuacion.grid(row=0, column=1, padx=5, pady=10)
        self.entry_ecuacion.bind("<Return>", self.analizar_ui)
        self.entry_ecuacion.bind("<KP_Enter>", self.analizar_ui)

        ctk.CTkLabel(self.frame_entrada, text="Rango ±:").grid(row=0, column=2, padx=(8, 2))
        self.entry_rango = ctk.CTkEntry(self.frame_entrada, width=55, justify="center")
        self.entry_rango.insert(0, "12")
        self.entry_rango.grid(row=0, column=3, padx=4)

        self.btn_analizar = ctk.CTkButton(
            self.frame_entrada, text="Analizar y Graficar", width=140, command=self.analizar_ui
        )
        self.btn_analizar.grid(row=0, column=4, padx=(6, 12), pady=10)

        # ========================================================
        # 3. EJEMPLOS RÁPIDOS DE CÓNICAS
        # ========================================================
        self.frame_ejemplos = ctk.CTkFrame(self, corner_radius=15)
        self.frame_ejemplos.grid(row=2, column=0, padx=15, pady=(5, 15))

        ejemplos = [
            ("Circunferencia", "(x - 2)^2 + (y + 1)^2 = 16"),
            ("Elipse", "(x + 1)^2/25 + (y - 2)^2/9 = 1"),
            ("Parábola", "y^2 - 8*x + 16 = 0"),
            ("Hipérbola", "x^2/9 - y^2/16 = 1"),
        ]
        for idx, (nombre, eq) in enumerate(ejemplos):
            ctk.CTkButton(
                self.frame_ejemplos, text=f"Ej. {nombre}", width=130,
                command=lambda e=eq: self._cargar_ejemplo(e)
            ).grid(row=0, column=idx, padx=6, pady=8)

    def _cargar_ejemplo(self, ecuacion):
        self.entry_ecuacion.delete(0, "end")
        self.entry_ecuacion.insert(0, ecuacion)
        self.analizar_ui()

    def _configurar_ejes(self, rango=12):
        self.ax.clear()
        self.ax.axhline(0, color="black", linewidth=0.9)
        self.ax.axvline(0, color="black", linewidth=0.9)
        self.ax.set_xlim(-rango, rango)
        self.ax.set_ylim(-rango, rango)
        self.ax.set_aspect("equal", adjustable="box")
        self.ax.grid(True, linestyle="--", alpha=0.5)
        self.canvas.draw()

    def analizar_ui(self, event=None):
        eq_txt = self.entry_ecuacion.get()
        if not eq_txt.strip():
            return

        try:
            rango = float(self.entry_rango.get())
        except ValueError:
            rango = 12.0

        try:
            info = self.con_mod.analizar_conica(eq_txt)

            # 1. Mostrar propiedades en LaTeX
            img = self.renderizar_latex(info["lineas_latex"])
            self.label_salida.configure(image=img, text="")
            self.label_salida.image = img

            # 2. Graficar curva implícita f(x, y) = 0 y puntos notables
            self._configurar_ejes(rango)
            X, Y, Z = self.con_mod.evaluar_malla_2d(info["expr"], rango=rango)
            self.ax.contour(X, Y, Z, levels=[0], colors=["#1f77b4"], linewidths=2.2)

            puntos = info["puntos"]
            if "centro" in puntos:
                cx, cy = puntos["centro"]
                self.ax.scatter([cx], [cy], color="#2ca02c", zorder=5, s=55, label=f"Centro ({cx:g}, {cy:g})")
            if "vertice" in puntos:
                vx, vy = puntos["vertice"]
                self.ax.scatter([vx], [vy], color="#2ca02c", zorder=5, s=55, label=f"Vértice ({vx:g}, {vy:g})")
            if "focos" in puntos:
                fx = [p[0] for p in puntos["focos"]]
                fy = [p[1] for p in puntos["focos"]]
                self.ax.scatter(fx, fy, color="#d62728", zorder=5, s=55, label="Focos")

            if puntos:
                self.ax.legend(loc="upper right")
            self.ax.set_title(info["tipo"])
            self.canvas.draw()

        except Exception as e:
            self.label_salida.configure(image="", text=f"Error al analizar cónica: {e}")

    def renderizar_latex(self, lineas_latex, tamano_fuente=14):
        fig, ax = plt.subplots(figsize=(5.5, 3), dpi=140)
        fig.patch.set_alpha(0.0)
        ax.axis("off")

        color_texto = "white" if ctk.get_appearance_mode() == "Dark" else "black"

        # Dibujamos cada línea separada verticalmente para que mathtext no falle con \\[8pt]
        n = len(lineas_latex)
        for i, linea in enumerate(lineas_latex):
            pos_y = 0.85 - i * (0.7 / max(n - 1, 1)) if n > 1 else 0.5
            ax.text(
                0.5, pos_y,
                f"${linea}$",
                fontsize=tamano_fuente,
                color=color_texto,
                ha="center",
                va="center"
            )

        buffer = io.BytesIO()
        plt.savefig(buffer, format="png", bbox_inches="tight", pad_inches=0.1, transparent=True)
        plt.close(fig)
        buffer.seek(0)

        imagen_pil = Image.open(buffer)
        return ctk.CTkImage(light_image=imagen_pil, dark_image=imagen_pil, size=imagen_pil.size)