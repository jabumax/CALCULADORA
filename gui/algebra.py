from tkinter import StringVar
import customtkinter as ctk
from modules.algebramod import AlgebraModule
import io
import matplotlib.pyplot as plt
from PIL import Image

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
        self.frame_entry.grid(column=1, row=0, sticky="nsew")
        if self.frame_entrada_button.get() == "normal":
            self.frame_entry.bind("<KeyRelease>", self.llamadaModules)
        else:
            self.frame_entry.bind("<Return>", self.llamadaModules)

    def llamadaModules(self, event=None):
        value = self.frame_entry.get()
        valor = self.frame_entrada_button.get()

        if not value.strip():
            return

        #values=["simplificar", "despejar", "factorizar", "producto notable"]
        try:
            if valor == "normal":
                latex_str = self.al.normal(value)
                imgFormula = self.renderizarLatex(latex_str)

                self.label_salida.configure(image=imgFormula, text="")
                self.label_salida.image = imgFormula
            if valor == "simplificar":
                latex_str = self.al.simplify(value)
                imgFormula = self.renderizarLatex(latex_str)

                self.label_salida.configure(image=imgFormula, text="")
                self.label_salida.image = imgFormula
            if valor == "despejar":
                AlgebraModule.despejar(value)
            if valor == "factorizar":
                AlgebraModule.factorizar(value)
            if valor == "producto notable":
                AlgebraModule.notable(value)
        except Exception:
            pass

    def renderizarLatex(self, textoLatex, tamFuente=20):
        fig, ax = plt.subplots(figsize=(6, 1.5), dpi=150)
        fig.patch.set_alpha(0)
        ax.axis('off')

        colorTexto = "white" if ctk.get_appearance_mode() == "Dark" else "black"

        ax.text(
            0.5, 0.5,
            f"${textoLatex}$",
            fontsize = tamFuente,
            color = colorTexto,
            ha = "center",
            va = "center",
        )

        buffer = io.BytesIO()
        plt.savefig(buffer, format="png", bbox_inches="tight", pad_inches=0.1, transparent=True)
        plt.close(fig)
        buffer.seek(0)

        imagePil = Image.open(buffer)
        return ctk.CTkImage(light_image=imagePil, dark_image=imagePil, size=imagePil.size)