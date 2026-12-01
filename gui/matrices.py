"""
Este archivo se encarga de la parte gráfica de matrices, incluido:
- Enviar las matrices que se guardaran
- Mostrar las matrices guardadas
- Ingresar la va
- Mostrar los resultados en formato Latex
"""
import sympy
import io
import matplotlib.pyplot as plt
from PIL import Image
import customtkinter as ctk
from modules.matricesmod import Matrix

class Matrices(ctk.CTkFrame):
    """
    Clase Matrices que hereda de ctk.CTkFrame(La encargada de hacer los apartados para el grid)
    Incluye la creación de botones, el muestreo de los resultados, el ingreso de matrices, el ingreso de
     operaciones y la inicialización de la página matrices
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.mat = Matrix()
        self.celdasEntries = []

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)

        self.frameIzq()

        self.generar_cuadricula()

        self.frameDer()

    def frameIzq(self):
        """
        Función frameIzq, renderiza, aplica botones, el ingreso de matrices
         y ejecuta lo del frame izquierdo
        :return: None
        """
        self.panelIzq = ctk.CTkFrame(self, corner_radius=15, width=330)
        self.panelIzq.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="nsew")
        self.panelIzq.grid_rowconfigure(4, weight=1)

        ctk.CTkLabel(
            self.panelIzq,
            text="Definir Matriz",
            font=ctk.CTkFont(size=18, weight="bold")
        ).grid(row=0, column=0, padx=15, pady=(15, 10))

        self.frameConfig = ctk.CTkFrame(self.panelIzq, fg_color="transparent")
        self.frameConfig.grid(row=1, column=0, padx=15, pady=5)

        # Botón para elegir qué matriz definir, seguido del boton para filas y columnas
        self.comboNombre = ctk.CTkComboBox(
            self.frameConfig, values=["A", "B", "C", "D", "E", "F"],
            width=78
        )
        self.comboNombre.set("A")
        self.comboNombre.grid(row=0, column=0, padx=4)

        self.comboFilas = ctk.CTkComboBox(
            self.frameConfig,
            values=["1", "2", "3", "4"],
            width=60,
            command=self.generar_cuadricula
        )
        self.comboFilas.set("2")
        self.comboFilas.grid(row=0, column=1, padx=4)

        ctk.CTkLabel(self.frameConfig, text="x").grid(row=0, column=2, padx=2)

        self.comboCols = ctk.CTkComboBox(
            self.frameConfig,
            values=["1", "2", "3", "4"],
            width=60,
            command=self.generar_cuadricula
        )
        self.comboCols.set("2")
        self.comboCols.grid(row=0, column=3, padx=4)

        self.frameGridMatriz = ctk.CTkFrame(self.panelIzq, corner_radius=15)
        self.frameGridMatriz.grid(row=2, column=0, padx=15, pady=10)

        self.bnSave = ctk.CTkButton(
            self.panelIzq,
            text="Guardar Matriz",
            command=self.guardar_matriz_ui
        )
        self.bnSave.grid(row=3, column=0, padx=15, pady=5, sticky="ew")

        self.scrollGuardadas = ctk.CTkScrollableFrame(
            self.panelIzq,
            label_text="Matrices Guardadas",
        )
        self.scrollGuardadas.grid(row=4, column=0, padx=15, pady=(10, 15), sticky="nsew")

    def frameDer(self):
        """
        Función frameDer, que renderiza, el resultado, el formato en de entrada, el botón
         de Enter y la creación de botones
        :return: None
        """
        self.panelDer = ctk.CTkFrame(self, corner_radius=15)
        self.panelDer.grid(row=0, column=1, padx=15, pady=(15, 5), sticky="nsew")
        self.panelDer.grid_rowconfigure(0, weight=1)
        self.panelDer.grid_columnconfigure(0, weight=1)

        self.frameSalida = ctk.CTkFrame(self.panelDer, corner_radius=15)
        self.frameSalida.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="nsew")
        self.frameSalida.grid_columnconfigure(0, weight=1)
        self.frameSalida.grid_rowconfigure(0, weight=1)

        self.label_salida = ctk.CTkLabel(
            self.frameSalida,
            text="Guarda una matriz a la izquierda y excribe abajo la operacion:",
            font=ctk.CTkFont(size=15)
        )
        self.label_salida.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        self.frameEntrada = ctk.CTkFrame(self.panelDer, corner_radius=15)
        self.frameEntrada.grid(row=1, column=0, padx=15, pady=5, sticky="ew")
        self.frameEntrada.grid_columnconfigure(0, weight=1)

        self.entryComando = ctk.CTkEntry(
            self.frameEntrada,
            placeholder_text="Ej: det(A)= | A * B | inv(A) | trans(A)",
            height=38
        )
        self.entryComando.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="ew")
        self.entryComando.bind("<Return>", self.ejecutar_comando)
        self.entryComando.bind("<KP_Enter>", self.ejecutar_comando)

        self.bnCalcular = ctk.CTkButton(
            self.frameEntrada,
            text="Calcular",
            width=100,
            height=38,
            command=self.ejecutar_comando
        )
        self.bnCalcular.grid(row=0, column=1, padx=(5, 10), pady=10)

        self.frameButtons = ctk.CTkFrame(self.panelDer, corner_radius=15)
        self.frameButtons.grid(row=2, column=0, padx=15, pady=(5, 15))

        # Aquí es en el ciclo, (textoBtn, insertar)
        botones = [
            ("det()", "det("),
            ("inv()", "inv("),
            ("trans()", "trans("),
            ("rref()", "rref("),
            ("rango()", "rango("),
            ("A", "A"),
            ("B", "B"),
            ("C", "C"),
            ("D", "D"),
            ("E", "E"),
            ("+", " + "),
            ("*", " * "),
            ("=", " = ")
        ]

        for idx, (textoBtn, insertar) in enumerate(botones):
            btn = ctk.CTkButton(
                self.frameButtons,
                text=textoBtn,
                width=65,
                command=lambda s=insertar: self.insertar_simbolo(s)
            )
            btn.grid(row=0, column=idx, padx=4, pady=8)

    def generar_cuadricula(self, _=None):
        """
        Función que genera el formato de ingreso de las matrices en
         el frame izquierdo
        """
        for widget in self.frameGridMatriz.winfo_children():
            widget.destroy()

        self.celdasEntries.clear()

        filas = int(self.comboFilas.get())
        cols = int(self.comboCols.get())

        for f in range(filas):
            filaWidget = []
            for c in range(cols):
                celda = ctk.CTkEntry(
                    self.frameGridMatriz,
                    width=55,
                    justify="center",
                    placeholder_text="0"
                )
                celda.grid(row=f, column=c, padx=4, pady=4)
                filaWidget.append(celda)
            self.celdasEntries.append(filaWidget)

    def guardar_matriz_ui(self):
        """
        Función que manda al backEnd la matriz ingresada y la
         guarda en ella
        :return: None
        """
        nombre = self.comboNombre.get()
        # Guarda el formato de matrices como [["col1", "col2"], ["3" , "4"]]
        datos = [[celda.get() for celda in fila] for fila in self.celdasEntries]
        letras = ["A", "B", "C", "D", "E", "F"]

        try:
            # Regresa dos valores "A =" y la matriz
            prefijo, mat_sympy = self.mat.guardarmatriz(nombre, datos)
            self.actualizar_lista_guardadas()

            img = self.renderizar_Latex(mat_sympy, prefijo=prefijo)
            self.label_salida.configure(image=img, text="")
            self.label_salida.image = img

            for letra in letras:
                if letra not in self.mat.matrices:
                    self.comboNombre.set(letra)
                    break
        except Exception as e:
            self.label_salida.configure(image="", text=f"Error al guardar matriz: {e}")

    def actualizar_lista_guardadas(self):
        """
        Función que muestra todas las matrices guardadas en el backEnd
        :return: None
        """
        for widget in self.scrollGuardadas.winfo_children():
            widget.destroy()

        for nombre, matriz in self.mat.matrices.items():
            filas, cols = matriz.shape # Regresa la cantidad de filas y columnas (int)
            tarjeta = ctk.CTkFrame(self.scrollGuardadas)
            tarjeta.pack(fill="x", pady=4, padx=4)

            # Lee los valores de las filas y columnas que hay en la matriz a revisar
            filas_txt = [" ".join(str(matriz[f, c]) for c in range(cols)) for f in range(filas)]
            preview = f"Matriz {nombre} ({filas}x{cols}):\n" + "\n".join(filas_txt)

            lbl = ctk.CTkLabel(tarjeta, text=preview, justify="left", font=ctk.CTkFont(size=12))
            lbl.pack(side="left", padx=8, pady=6)

            btnUsar = ctk.CTkButton(
                tarjeta,
                text=f"+{nombre}",
                width=40,
                command=lambda n=nombre: self.insertar_simbolo(n)
            )
            btnUsar.pack(side="right", padx=6)

    def insertar_simbolo(self, nombre):
        """
        Función que escribe en el entry los string de los botones escritos
        :param nombre: string de los valores
        :return: None
        """
        self.entryComando.insert("insert", nombre)
        self.entryComando.focus()

    def ejecutar_comando(self, event=None):
        """
        Función que enviara lo ingresado en Entry al backEnd para su desarrollo
        :return: None
        """
        comando = self.entryComando.get()
        if not comando.strip():
            return

        try:
            prefijo, resultado = self.mat.calcular(comando) # Regresa el nombre de la matriz (opcional) y el resultado
            img = self.renderizar_Latex(resultado, prefijo=prefijo)
            self.label_salida.configure(image=img, text="")
            self.label_salida.image = img
        except Exception as e:
            self.label_salida.configure(image="", text=f"Error en la operación: {e}")

    # Uso de IA
    def renderizar_Latex(self, contenido, prefijo="", tamañoFuente=18):
        colorTexto = "white" if ctk.get_appearance_mode() == "Dark" else "black"

        # Caso 1: El resultado es una matriz de SymPy (inv, trans, rref, guardar, A*B, etc.)
        if isinstance(contenido, sympy.MatrixBase):
            filas, cols = contenido.shape
            ancho_fig = max(3.5, cols * 1.1 + (1.5 if prefijo else 0.5))
            alto_fig = max(1.6, filas * 0.65)

            fig, ax  = plt.subplots(figsize=(ancho_fig, alto_fig), dpi=150)
            fig.patch.set_alpha(0.0)
            ax.axis("off")

            inicio_x = 0.0

            if prefijo:
                ax.text(0.02, 0.5, f"${prefijo}$", fontsize=tamañoFuente, color=colorTexto, ha="left", va="center")
                inicio_x = 0.28

            # Corchetes izquierdo y derecho escalados a la altura de la matriz
            escala_corchete = tamañoFuente * max(1.6, filas * 0.95)
            ax.text(inicio_x + 0.04, 0.5, "[", fontsize=escala_corchete, color=colorTexto, ha="center", va="center",
                    fontweight="light")
            ax.text(0.96, 0.5, "]", fontsize=escala_corchete, color=colorTexto, ha="center", va="center",
                    fontweight="light")

            # Dibujar cada celda individualmente en LaTeX (soporta fracciones, raíces, etc.)
            ancho_util = 0.96 - (inicio_x + 0.08)
            for f in range(filas):
                pos_y = 1.0 - (f + 0.5) / filas
                for c in range(cols):
                    pos_x = (inicio_x + 0.08) + (c + 0.5) * (ancho_util / cols)
                    celda_latex = sympy.latex(contenido[f, c])
                    ax.text(pos_x, pos_y, f"${celda_latex}$", fontsize=tamañoFuente - 2, color=colorTexto, ha="center",
                            va="center")

        # Caso 2: El resultado es un escalar o expresión simple (det, rango, traza)
        else:
            texto_final = f"{prefijo} {sympy.latex(contenido)}".strip()
            fig, ax = plt.subplots(figsize=(6, 2), dpi=150)
            fig.patch.set_alpha(0.0)
            ax.axis("off")
            ax.text(0.5, 0.5, f"${texto_final}$", fontsize=tamañoFuente, color=colorTexto, ha="center", va="center")

        buffer = io.BytesIO()
        plt.savefig(buffer, format="png", bbox_inches="tight", pad_inches=0.1, transparent=True)
        plt.close(fig)
        buffer.seek(0)

        imagen_pil = Image.open(buffer)
        return ctk.CTkImage(light_image=imagen_pil, dark_image=imagen_pil, size=imagen_pil.size)