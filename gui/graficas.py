"""
Este archivo se encarga de la parte gráfica de gráficas 2D y 3D, incluido:
- Ingresar y guardar múltiples funciones matemáticas
- Realizar operaciones rápidas entre funciones (suma, resta, multiplicación, división)
- Calcular y marcar puntos de intersección en 2D
- Renderizar gráficas interactivas en 2D y superficies en 3D con Matplotlib
"""
import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from modules.graficasmod import GraficasModule

class Graficas(ctk.CTkFrame):
    """
    Clase Gráficas que hereda de ctk.CTkFrame (encargada de estructurar la vista en dos paneles)
    Incluye la creación de controles de entrada, selector 2D/3D, rangos de ejes, operaciones rápidas,
    lista de gráficas activas y el lienzo interactivo de Matplotlib
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.graf_mod = GraficasModule()
        self.colores = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#ff7f0e", "#17becf"]

        # Rejilla principal: Panel izquierdo (controles) | Panel derecho (gráfica)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)

        self.frameIzq()

        # PANEL DERECHO: LIENZO DE MATPLOTLIB INTERACTIVO
        self.panel_der = ctk.CTkFrame(self, corner_radius=15)
        self.panel_der.grid(row=0, column=1, padx=(5, 10), pady=10, sticky="nsew")
        self.panel_der.grid_rowconfigure(0, weight=1)
        self.panel_der.grid_rowconfigure(1, weight=0)
        self.panel_der.grid_columnconfigure(0, weight=1)

        self.figura = plt.Figure(figsize=(7, 5), dpi=100)
        self.ax = self.figura.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(self.figura, master=self.panel_der)
        self.canvas.get_tk_widget().grid(row=0, column=0, padx=10, pady=(10, 0), sticky="nsew")

        # Barra de herramientas nativa (Zoom, Mover, Guardar imagen)
        self.frame_toolbar = ctk.CTkFrame(self.panel_der, fg_color="transparent")
        self.frame_toolbar.grid(row=1, column=0, padx=10, pady=5, sticky="ew")
        self.toolbar = NavigationToolbar2Tk(self.canvas, self.frame_toolbar)
        self.toolbar.update()

        self.configurar_ejes_2d()
        self.canvas.draw()

    def frameIzq(self):
        # PANEL IZQUIERDO: ENTRADA DE FUNCIONES Y OPERACIONES
        self.panel_izq = ctk.CTkFrame(self, corner_radius=15, width=340)
        self.panel_izq.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="nsew")
        self.panel_izq.grid_rowconfigure(4, weight=1)

        # Selector de modo 2D / 3D
        self.modo_grafico = ctk.CTkSegmentedButton(
            self.panel_izq,
            values=["2D", "3D"],
            command=self.cambiar_dimension
        )
        self.modo_grafico.set("2D")
        self.modo_grafico.grid(row=0, column=0, padx=15, pady=(15, 10), sticky="ew")

        # Caja para agregar nuevas funciones
        self.frame_add = ctk.CTkFrame(self.panel_izq, fg_color="transparent")
        self.frame_add.grid(row=1, column=0, padx=15, pady=5, sticky="ew")
        self.frame_add.grid_columnconfigure(0, weight=1)

        self.entry_funcion = ctk.CTkEntry(
            self.frame_add,
            placeholder_text="Ej: x^2 - 4  |  sin(x)  |  f + g",
            height=36
        )
        self.entry_funcion.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        self.entry_funcion.bind("<Return>", self.agregar_funcion_ui)
        self.entry_funcion.bind("<KP_Enter>", self.agregar_funcion_ui)

        self.btn_agregar = ctk.CTkButton(
            self.frame_add, text="Graficar", width=85, height=36,
            command=self.agregar_funcion_ui
        )
        self.btn_agregar.grid(row=0, column=1)

        # Rango de ejes
        self.frame_rango = ctk.CTkFrame(self.panel_izq, fg_color="transparent")
        self.frame_rango.grid(row=2, column=0, padx=15, pady=5, sticky="ew")

        ctk.CTkLabel(self.frame_rango, text="Rango X:").pack(side="left", padx=(0, 5))
        self.entry_xmin = ctk.CTkEntry(self.frame_rango, width=55, justify="center")
        self.entry_xmin.insert(0, "-10")
        self.entry_xmin.pack(side="left", padx=2)

        ctk.CTkLabel(self.frame_rango, text="a").pack(side="left", padx=4)
        self.entry_xmax = ctk.CTkEntry(self.frame_rango, width=55, justify="center")
        self.entry_xmax.insert(0, "10")
        self.entry_xmax.pack(side="left", padx=2)

        ctk.CTkButton(
            self.frame_rango, text="Aplicar", width=65,
            command=self.redibujar_todo
        ).pack(side="right")

        # Operaciones rápidas entre funciones (f y g)
        self.frame_ops = ctk.CTkFrame(self.panel_izq, corner_radius=10)
        self.frame_ops.grid(row=3, column=0, padx=15, pady=8, sticky="ew")

        ctk.CTkLabel(
            self.frame_ops, text="Operaciones rápidas (f y g):",
            font=ctk.CTkFont(size=12, weight="bold")
        ).grid(row=0, column=0, columnspan=4, padx=8, pady=(6, 4), sticky="w")

        ops = [
            ("f + g", "f + g"),
            ("f - g", "f - g"),
            ("f * g", "f * g"),
            ("f / g", "f / g"),
        ]
        for idx, (lbl, expr) in enumerate(ops):
            ctk.CTkButton(
                self.frame_ops, text=lbl, width=65, height=28,
                command=lambda e=expr: self.operacion_rapida(e)
            ).grid(row=1, column=idx, padx=4, pady=(2, 8))

        self.btn_interseccion = ctk.CTkButton(
            self.frame_ops, text="Intersecciones (f ∩ g)", height=28,
            fg_color="#2e7d32", hover_color="#1b5e20",
            command=self.mostrar_intersecciones
        )
        self.btn_interseccion.grid(row=2, column=0, columnspan=4, padx=6, pady=(0, 8), sticky="ew")

        # Lista de funciones activas
        self.scroll_funciones = ctk.CTkScrollableFrame(
            self.panel_izq, label_text="Gráficas activas"
        )
        self.scroll_funciones.grid(row=4, column=0, padx=15, pady=(5, 5), sticky="nsew")

        # Etiqueta de estado / intersecciones y botón Limpiar
        self.label_info = ctk.CTkLabel(
            self.panel_izq, text="Listo para graficar.", wraplength=300,
            font=ctk.CTkFont(size=12)
        )
        self.label_info.grid(row=5, column=0, padx=15, pady=4)

        self.btn_limpiar = ctk.CTkButton(
            self.panel_izq, text="Limpiar todo", fg_color="#b71c1c", hover_color="#7f0000",
            command=self.limpiar_todo
        )
        self.btn_limpiar.grid(row=6, column=0, padx=15, pady=(4, 15), sticky="ew")

    def cambiar_dimension(self, modo):
        """
        Función que cambia el texto de ayuda del Entry según el modo seleccionado (2D o 3D)
        y actualiza el lienzo gráfico
        :param modo: string con la dimensión elegida ("2D" o "3D")
        :return: None
        """
        if modo == "3D":
            self.entry_funcion.configure(placeholder_text="Ej: sin(sqrt(x^2 + y^2))  |  x^2 - y^2")
        else:
            self.entry_funcion.configure(placeholder_text="Ej: x^2 - 4  |  sin(x)  |  f + g")
        self.redibujar_todo()

    def agregar_funcion_ui(self, event=None):
        """
        Función que manda al backEnd la función ingresada en el Entry, la guarda
        y actualiza la lista y la gráfica
        :return: None
        """
        texto = self.entry_funcion.get()
        if not texto.strip():
            return

        try:
            nombre, expr = self.graf_mod.agregar_funcion(texto)
            self.entry_funcion.delete(0, "end")
            self.label_info.configure(text=f"Agregada: {nombre}(x) = {expr}")
            self.actualizar_lista_ui()
            self.redibujar_todo()
        except Exception as e:
            self.label_info.configure(text=f"Error en función: {e}")

    def operacion_rapida(self, expresion_op):
        """
        Función que ejecuta una operación rápida entre las funciones f y g
         y la agrega como una nueva gráfica
        :param expresion_op: string con la operación a realizar (ej. "f + g")
        :return: None
        """
        if "f" not in self.graf_mod.funciones or "g" not in self.graf_mod.funciones:
            self.label_info.configure(text="Primero grafica al menos dos funciones (f y g).")
            return
        try:
            nombre, expr = self.graf_mod.agregar_funcion(expresion_op)
            self.label_info.configure(text=f"Operación {expresion_op} guardada como {nombre}")
            self.actualizar_lista_ui()
            self.redibujar_todo()
        except Exception as e:
            self.label_info.configure(text=f"Error al operar: {e}")

    def mostrar_intersecciones(self):
        """
        Función que solicita al backEnd los puntos de intersección entre f y g
         dentro del rango actual y los dibuja en el plano 2D
        :return: None
        """
        if self.modo_grafico.get() == "3D":
            self.label_info.configure(text="Las intersecciones aplican en modo 2D.")
            return
        try:
            xmin = float(self.entry_xmin.get())
            xmax = float(self.entry_xmax.get())
            puntos = self.graf_mod.calcular_intersecciones("f", "g", xmin, xmax)
            self.redibujar_todo(puntos_extra=puntos)

            if puntos:
                self.label_info.configure(text=f"Intersecciones f ∩ g: {puntos}")
            else:
                self.label_info.configure(text="No se encontraron cruces reales en este rango.")
        except Exception as e:
            self.label_info.configure(text=f"Error en intersección: {e}")

    def actualizar_lista_ui(self):
        """
        Función que muestra todas las funciones guardadas en el backEnd
         dentro del panel desplazable izquierdo
        :return: None
        """
        for widget in self.scroll_funciones.winfo_children():
            widget.destroy()

        for idx, (nombre, expr) in enumerate(self.graf_mod.funciones.items()):
            color = self.colores[idx % len(self.colores)]
            fila = ctk.CTkFrame(self.scroll_funciones)
            fila.pack(fill="x", pady=3, padx=3)

            indicador = ctk.CTkLabel(fila, text="●", text_color=color, font=ctk.CTkFont(size=16))
            indicador.pack(side="left", padx=(8, 4))

            lbl = ctk.CTkLabel(
                fila, text=f"{nombre} = {expr}",
                font=ctk.CTkFont(size=12), anchor="w"
            )
            lbl.pack(side="left", fill="x", expand=True, padx=4)

            btn_del = ctk.CTkButton(
                fila, text="✕", width=28, height=24,
                fg_color="transparent", text_color="red",
                command=lambda n=nombre: self.eliminar_funcion_ui(n)
            )
            btn_del.pack(side="right", padx=4)

    def eliminar_funcion_ui(self, nombre):
        """
        Función que elimina una función específica del backEnd y redibuja el lienzo
        :param nombre: string con el nombre de la función a eliminar (ej. "f")
        :return: None
        """
        self.graf_mod.eliminar_funcion(nombre)
        self.actualizar_lista_ui()
        self.redibujar_todo()

    def limpiar_todo(self):
        """
        Función que borra todas las funciones guardadas en el backEnd y limpia la gráfica
        :return: None
        """
        self.graf_mod.limpiar_funciones()
        self.actualizar_lista_ui()
        self.label_info.configure(text="Lienzo limpio.")
        self.redibujar_todo()

    def configurar_ejes_2d(self):
        """
        Función que limpia la figura y dibuja los ejes cartesianos X/Y junto con la cuadrícula
        :return: None
        """
        self.figura.clear()
        self.ax = self.figura.add_subplot(111)
        self.ax.axhline(0, color="black", linewidth=1)
        self.ax.axvline(0, color="black", linewidth=1)
        self.ax.grid(True, linestyle="--", alpha=0.5)

    def redibujar_todo(self, puntos_extra=None):
        """
        Función que evalúa y traza todas las funciones activas en el lienzo
         ya sea en modo 2D o 3D
        :param puntos_extra: lista opcional de duples (x, y) para marcar intersecciones
        :return: None
        """
        modo = self.modo_grafico.get()
        try:
            xmin = float(self.entry_xmin.get())
            xmax = float(self.entry_xmax.get())
        except ValueError:
            xmin, xmax = -10, 10

        if modo == "2D":
            self.configurar_ejes_2d()
            self.ax.set_xlim(xmin, xmax)

            for idx, (nombre, expr) in enumerate(self.graf_mod.funciones.items()):
                color = self.colores[idx % len(self.colores)]
                try:
                    xs, ys = self.graf_mod.evaluar_2d(expr, xmin, xmax)
                    self.ax.plot(xs, ys, label=f"{nombre}(x) = {expr}", color=color, linewidth=2)
                except Exception as e:
                    self.label_info.configure(text=f"No se pudo graficar {nombre}: {e}")

            if puntos_extra:
                px = [p[0] for p in puntos_extra]
                py = [p[1] for p in puntos_extra]
                self.ax.scatter(px, py, color="black", zorder=5, s=50, label="Intersección")

            if self.graf_mod.funciones:
                self.ax.legend(loc="upper right")

        else:  # Modo 3D
            self.figura.clear()
            self.ax = self.figura.add_subplot(111, projection="3d")
            rango = max(abs(xmin), abs(xmax))

            for idx, (nombre, expr) in enumerate(self.graf_mod.funciones.items()):
                try:
                    X, Y, Z = self.graf_mod.evaluar_3d(expr, rango=rango)
                    self.ax.plot_surface(X, Y, Z, cmap="viridis", alpha=0.8)
                    self.ax.set_title(f"{nombre}(x, y) = {expr}")
                except Exception as e:
                    self.label_info.configure(text=f"Error 3D en {nombre}: {e}")

        self.canvas.draw()