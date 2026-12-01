"""
Este archivo se encarga de la parte gráfica de secciones cónicas, incluido:
- Ingresar ecuaciones de cónicas en forma general o canónica
- Cargar ejemplos rápidos (circunferencia, elipse, parábola e hipérbola)
- Mostrar las propiedades geométricas calculadas en formato LaTeX
- Graficar la curva en el plano cartesiano junto con su centro, vértice y focos
"""
import io
import matplotlib.pyplot as plt
from PIL import Image
import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from modules.conicasmod import ConicasModule


class Conicas(ctk.CTkFrame):
    """
    Clase Conicas que hereda de ctk.CTkFrame (encargada de estructurar la vista del módulo)
    Incluye el panel superior dividido (propiedades en LaTeX y gráfica 2D), la barra de entrada
    de ecuaciones con selector de rango y los botones de ejemplos rápidos
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.con_mod = ConicasModule()

        # Configuración general de la rejilla: superior (resultados) | entrada | ejemplos
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_columnconfigure(0, weight=1)

        # Panel superior: propiedades en LaTeX (izquierda) y gráfica 2D (derecha)
        self.frame_superior = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_superior.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="nsew")
        self.frame_superior.grid_rowconfigure(0, weight=1)
        self.frame_superior.grid_columnconfigure(0, weight=1)
        self.frame_superior.grid_columnconfigure(1, weight=1)

        # Izquierda: contenedor de propiedades geométricas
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

        # Derecha: plano cartesiano con Matplotlib
        self.frame_grafica = ctk.CTkFrame(self.frame_superior, corner_radius=15)
        self.frame_grafica.grid(row=0, column=1, padx=(5, 0), sticky="nsew")
        self.frame_grafica.grid_rowconfigure(0, weight=1)
        self.frame_grafica.grid_rowconfigure(1, weight=0)
        self.frame_grafica.grid_columnconfigure(0, weight=1)

        self.figura = plt.Figure(figsize=(5.5, 4), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figura, master=self.frame_grafica)
        self.canvas.get_tk_widget().grid(row=0, column=0, padx=10, pady=(10, 0), sticky="nsew")

        # Barra de herramientas nativa de Matplotlib (zoom, desplazamiento, guardar imagen)
        self.frame_toolbar = ctk.CTkFrame(self.frame_grafica, fg_color="transparent")
        self.frame_toolbar.grid(row=1, column=0, padx=10, pady=2, sticky="ew")
        self.toolbar = NavigationToolbar2Tk(self.canvas, self.frame_toolbar)
        self.toolbar.update()

        self._configurar_ejes()

        # Barra central: entrada de ecuación, selector de rango y botón Analizar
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

        # Panel inferior: botones de ejemplos rápidos de cónicas
        self.frame_ejemplos = ctk.CTkFrame(self, corner_radius=15)
        self.frame_ejemplos.grid(row=2, column=0, padx=15, pady=(5, 15))

        # Lista de tuplas para el loop de botones: (nombre de la cónica, ecuación)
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
        """
        Función interna que escribe una ecuación de ejemplo en el Entry
         y ejecuta automáticamente su análisis y gráfica
        :param ecuacion: string con la ecuación de la cónica a cargar
        :return: None
        """
        self.entry_ecuacion.delete(0, "end")
        self.entry_ecuacion.insert(0, ecuacion)
        self.analizar_ui()

    def _configurar_ejes(self, rango=12):
        """
        Función interna que limpia el plano cartesiano, dibuja los ejes X/Y
         y mantiene proporción 1:1 para evitar deformaciones visuales
        :param rango: float con los límites simétricos [-rango, rango] de ambos ejes
        :return: None
        """
        self.ax.clear()
        self.ax.axhline(0, color="black", linewidth=0.9)
        self.ax.axvline(0, color="black", linewidth=0.9)
        self.ax.set_xlim(-rango, rango)
        self.ax.set_ylim(-rango, rango)
        self.ax.set_aspect("equal", adjustable="box")
        self.ax.grid(True, linestyle="--", alpha=0.5)
        self.canvas.draw()

    def analizar_ui(self, event=None):
        """
        Función que manda al backEnd la ecuación ingresada, renderiza sus propiedades
         en LaTeX y traza la curva junto con sus puntos notables (centro, vértice y focos)
        :return: None
        """
        eq_txt = self.entry_ecuacion.get()
        if not eq_txt.strip():
            return

        try:
            rango = float(self.entry_rango.get())
        except ValueError:
            rango = 12.0

        try:
            # Regresa un diccionario con tipo, lineas_latex, expr y puntos notables
            info = self.con_mod.analizar_conica(eq_txt)

            # 1. Mostrar propiedades en LaTeX en el panel izquierdo
            img = self.renderizar_latex(info["lineas_latex"])
            self.label_salida.configure(image=img, text="")
            self.label_salida.image = img

            # 2. Graficar curva implícita f(x, y) = 0 mediante contorno de nivel 0
            self._configurar_ejes(rango)
            X, Y, Z = self.con_mod.evaluar_malla_2d(info["expr"], rango=rango)
            self.ax.contour(X, Y, Z, levels=[0], colors=["#1f77b4"], linewidths=2.2)

            # Dibujar puntos notables si existen en el diccionario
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

    # Uso de IA
    def renderizar_latex(self, lineas_latex, tamano_fuente=14):
        """
        Función que convierte una lista de cadenas en formato LaTeX a una imagen
         transparente compatible con CustomTkinter dibujando cada línea por separado
        :param lineas_latex: lista de strings en sintaxis LaTeX
        :param tamano_fuente: int con el tamaño de fuente para el renderizado
        :return: ctk.CTkImage con las propiedades renderizadas
        """
        fig, ax = plt.subplots(figsize=(5.5, 3), dpi=140)
        fig.patch.set_alpha(0.0)
        ax.axis("off")

        color_texto = "white" if ctk.get_appearance_mode() == "Dark" else "black"

        # Dibujamos cada línea separada verticalmente para evitar errores de salto en mathtext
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