from tkinter import StringVar
import customtkinter as ctk
from modules.algebramod import AlgebraModule

class Algebra(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.al = AlgebraModule()
        self.salida = StringVar()

        self.frame_algebra = ctk.CTkFrame(self, corner_radius=15)
        self.frame_algebra.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        self.frame_algebra.grid_rowconfigure(0, weight=0)
        self.frame_algebra.grid_rowconfigure(1, weight=0)
        self.frame_algebra.grid_rowconfigure(2, weight=0)
        self.frame_algebra.grid_columnconfigure(0, weight=1)

        self.frameSalida()

        self.frameEntrada()

        self.frame_buttons = ctk.CTkFrame(self.frame_algebra, corner_radius=15)
        self.frame_buttons.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")

    def frameSalida(self):
        self.frame_salida = ctk.CTkFrame(self.frame_algebra, corner_radius=15, width=200)
        self.frame_salida.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        self.label_salida = ctk.CTkLabel(
            self.frame_salida,
            text="Salida",
            textvariable=self.salida,
            height=200
        )
        self.label_salida.grid(column=0, row=0, padx=10, pady=10, sticky="nsew")

    def frameEntrada(self):
        self.frame_entrada = ctk.CTkFrame(self.frame_algebra, corner_radius=15)
        self.frame_entrada.grid(row=1, column=0, padx=150, pady=10, sticky="nsew")
        self.frame_entrada.grid_columnconfigure(1, weight=1)

        self.frame_entrada_button = ctk.CTkComboBox(
            self.frame_entrada,
            values=["normal", "simplificar", "despejar", "factorizar", "producto notable"]
        )
        self.frame_entrada_button.grid(column=0, row=0, padx=0, pady=0, sticky="nsew")
        input = StringVar()
        self.frame_entry = ctk.CTkEntry(
            self.frame_entrada,
            width=700,
            placeholder_text="Entrada",
            textvariable=input,
        )
        if self.frame_entrada_button.get() == "normal":
            self.frame_entry.bind("<KeyRelease>", self.llamadaModules)
        elif:
            self.frame_entry.bind("<Return>", self.llamadaModules)
        self.frame_entry.grid(column=1, row=0, sticky="nsew")

    def llamadaModules(self, event=None):
        value = self.frame_entry.get()
        valor = self.frame_entrada_button.get()

        #values=["simplificar", "despejar", "factorizar", "producto notable"]
        if valor == "normal":
            if str(self.al.normal(value)) != "None":
                self.salida.set(str(self.al.normal(value)))
            else:
                self.salida.set("Entrada no valida")
        if valor == "simplificar":
            if str(self.al.simplify(value)) != "None":
                self.salida.set(str(self.al.simplify(value)))
            else:
                self.salida.set("Entrada no valida")
        if valor == "despejar":
            AlgebraModule.despejar(value)
        if valor == "factorizar":
            AlgebraModule.factorizar(value)
        if valor == "producto notable":
            AlgebraModule.notable(value)
