import io
import matplotlib.pyplot as plt
from PIL import Image
import customtkinter as ctk
from modules.matricesmod import Matrix

class Matrices(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.mat = Matrix()
        self.celdasEntries = []

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)

        self.panelIzq = ctk.CTkFrame(self, corner_radius = 15, width=330)
        self.panelIzq.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="nsew")
        self.panelIzq.grid_rowconfigure(4, weight=1)

        ctk.CTkLabel(
            self.panelIzq,
            text="Definir Matriz",
            font=ctk.CTkFont(size=18, weight="bold")
        ).grid(row=0, column=0, padx=15, pady=(15,10))

        self.frameConfig = ctk.CTkFrame(self.panelIzq, fg_color="transparent")
        self.frameConfig.grid(row=1, column=0, padx=15, pady=5)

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
            command= self.generar_cuadricula
        )
        self.comboFilas.set("2")
        self.comboFilas.grid(row=0, column=1, padx=4)

        ctk.CTkLabel(self.frameConfig, text="x").grid(row=0, column=2, padx=2)

        self.comboCols = ctk.CTkComboBox(
            self.frameConfig,
            values=["1", "2", "3", "4"],
            width=60,
            command= self.generar_cuadricula
        )
        self.comboCols.set("2")
        self.comboCols.grid(row=0, column=3, padx=4)

        self.frameGridMatriz = ctk.CTkFrame(self.panelIzq, corner_radius = 15)
        self.frameGridMatriz.grid(row=2, column=0, padx=15, pady=10)

        self.bnSave = ctk.CTkButton(
            self.panelIzq,
            text="Guardar Matriz",
            command=self.guardar_matriz_ui
        )
        self.bnSave.grid(row=3, column=0, padx=15, pady=5, sticky="ew")

        self.scrollGuardadas = ctk.CTkScrollableFrame(
            self.panelIzq,
            label_text= "Matrices Guardadas",
        )
        self.scrollGuardadas.grid(row=4, column=0, padx=15, pady=(10,15), sticky="nsew")

        self.generar_cuadricula()

        self.panelDer = ctk.CTkFrame(self, corner_radius=15)
        self.panelDer.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="nsew")
        self.panelDer.grid_rowconfigure(0, weight=1)
        self.panelDer.grid_columnconfigure(0, weight=1)

        self.label_salida = ctk.CTkLabel(
            self.frame_salida,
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
            command= self.ejecutar_comando
        )
        self.bnCalcular.grid(row=0, column=1, padx=(5, 10), pady=10)

        self.frameButtons =