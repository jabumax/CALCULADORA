"""
Este archivo se encarga de la parte gráfica de algebra, incluido:
- Mostrar botones y tener su uso incluido
- Mandar las ecuaciones a la parte logica, algebramod
- Mostrar los resultados en formato Latex
"""
from tkinter import StringVar
import customtkinter as ctk
from modules.algebramod import AlgebraModule
import io
import matplotlib.pyplot as plt
from PIL import Image

class Algebra(ctk.CTkFrame):
    """
    Clase Algebra que hereda de ctk.CTkFrame(La encargada de hacer los apartados para el grid)
    Incluye la creación de botones, el muestreo de los resultados, el ingreso de los resultados y
    la inicialización de la página Algebra
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.al = AlgebraModule()
        self.salida = StringVar()

        #Inicializa el frame que incluirá todo algebra
        self.frame_algebra = ctk.CTkFrame(self, corner_radius=15)
        self.frame_algebra.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        self.frame_algebra.grid_rowconfigure(0, weight=0)
        self.frame_algebra.grid_rowconfigure(1, weight=0)
        self.frame_algebra.grid_rowconfigure(2, weight=0)
        self.frame_algebra.grid_columnconfigure(0, weight=1)

        #Llamada a funcion para el frame de salida
        self.frameSalida()

        #Llamada a funcion para el frame de entrada y el combobox para la eleccion de modos
        self.frameEntrada()

        # Llamada a funcion para el frame que contendra los botones
        self.frameButtons()

    def insertar(self, simbolo):
        """
        Al presionar un boton llama a esta funcion para, ingresar el codigo del boton
        o borrar
        :param simbolo: variable string con el codigo del boton
        :return: None
        """
        # Si el boton presionado es para borrar, borrar en su totalidad o ingresar un dato lo elige aqui
        if simbolo == "delete":
            self.frame_entry.delete(0)
        elif simbolo == "deleteall":
            self.frame_entry.delete(0, "end")
        else:
            self.frame_entry.insert("insert", simbolo)
            self.frame_entry.focus()

    def frameSalida(self):
        """
        Funcion que forma el frame para la salida
        :return: None
        """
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
        """
        Crea el frame para la entrada de los valores requeridos, su trabajo tambien es llamar a la funcion
        para resolver los problemas
        :return: None
        """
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
        # Al presionar Enter se llama la funcion para la solcuion de los problemas
        self.frame_entry.bind("<Return>", self.llamadaModules)


    def llamadaModules(self, event=None):
        """
        Se manda a llamar esta funcion para que esta misma llame a la funcion requerida de algebramod
        :param event: None
        :return: None
        """
        value = self.frame_entry.get()
        valor = self.frame_entrada_button.get()

        if not value.strip():
            return

        #Decide entre los valores de los modos y resuelve la entrada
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
                latex_str = self.al.despejar(value)
                imgFormula = self.renderizarLatex(latex_str)

                self.label_salida.configure(image=imgFormula, text="")
                self.label_salida.image = imgFormula
            if valor == "factorizar":
                latex_str = self.al.factorizar(value)
                imgFormula = self.renderizarLatex(latex_str)

                self.label_salida.configure(image=imgFormula, text="")
                self.label_salida.image = imgFormula
            if valor == "producto notable":
                AlgebraModule.notable(value)
        except Exception:
            pass

    def renderizarLatex(self, textoLatex, tamFuente=20):
        fig, ax = plt.subplots(figsize=(6, 1.5), dpi=150)
        fig.patch.set_alpha(0)
        ax.axis('off')

        if ctk.get_appearance_mode() == "Dark":
            color = "white"
        else:
            color = "black"

        colorTexto = color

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

    def frameButtons(self):
        self.frame_buttons = ctk.CTkFrame(self.frame_algebra, corner_radius=15)
        self.frame_buttons.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")

        #BOTONES EN LA PRIMERA COLUMNA
        self.buttonSquare = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="a²", command=lambda: self.insertar("^2"))
        self.buttonSquare.grid(column=0, row=0, padx=5, pady=5, sticky="nsew")
        self.buttonSquareRoot = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="√", command=lambda: self.insertar("sqrt()"))
        self.buttonSquareRoot.grid(column=0, row=1, padx=5, pady=5, sticky="nsew")
        self.buttonSin = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="sin", command=lambda: self.insertar("sin()"))
        self.buttonSin.grid(column=0, row=2, padx=5, pady=5, sticky="nsew")
        self.buttonOpen = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="(", command=lambda: self.insertar("("))
        self.buttonOpen.grid(column=0, row=3, padx=5, pady=5, sticky="nsew")

        #BOTONES EN LA SEGUNDA COLUMNA
        self.buttonPot = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="a^b", command=lambda: self.insertar("^"))
        self.buttonPot.grid(column=1, row=0, padx=5, pady=5, sticky="nsew")
        self.buttonRoot = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="∛", command=lambda: self.insertar("cbrt()"))
        self.buttonRoot.grid(column=1, row=1, padx=5, pady=5, sticky="nsew")
        self.buttonCos = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="cos", command=lambda: self.insertar("cos()"))
        self.buttonCos.grid(column=1, row=2, padx=5, pady=5, sticky="nsew")
        self.buttonClose = ctk.CTkButton(self.frame_buttons, width=75, height=55, text=")", command=lambda: self.insertar(")"))
        self.buttonClose.grid(column=1, row=3, padx=5, pady=5, sticky="nsew")

        #BOTONES EN LA TERCERA COLUMNA
        self.buttonAbs = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="|a|", command=lambda: self.insertar("abs()"))
        self.buttonAbs.grid(column=2, row=0, padx=(5,40), pady=5, sticky="nsew")
        self.buttonPI = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="π", command=lambda: self.insertar("pi"))
        self.buttonPI.grid(column=2, row=1, padx=(5,40), pady=5, sticky="nsew")
        self.buttonTan = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="tan", command=lambda: self.insertar("tan()"))
        self.buttonTan.grid(column=2, row=2, padx=(5,40), pady=5, sticky="nsew")
        self.buttonComa = ctk.CTkButton(self.frame_buttons, width=75, height=55, text=",", command=lambda: self.insertar(","))
        self.buttonComa.grid(column=2, row=3, padx=(5,40), pady=5, sticky="nsew")

        #BOTONES EN LA CUARTA COLUMNA
        self.button7 = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="7", command=lambda: self.insertar("7"))
        self.button7.grid(column=3, row=0, padx=5, pady=5, sticky="nsew")
        self.button4 = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="4", command=lambda: self.insertar("4"))
        self.button4.grid(column=3, row=1, padx=5, pady=5, sticky="nsew")
        self.button1 = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="1", command=lambda: self.insertar("1"))
        self.button1.grid(column=3, row=2, padx=5, pady=5, sticky="nsew")
        self.button0 = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="0", command=lambda: self.insertar("0"))
        self.button0.grid(column=3, row=3, padx=5, pady=5, sticky="nsew")

        #BOTONES EN LA QUINTA COLUMNA
        self.button8 = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="8", command=lambda: self.insertar("8"))
        self.button8.grid(column=4, row=0, padx=5, pady=5, sticky="nsew")
        self.button5 = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="5", command=lambda: self.insertar("5"))
        self.button5.grid(column=4, row=1, padx=5, pady=5, sticky="nsew")
        self.button2 = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="2", command=lambda: self.insertar("2"))
        self.button2.grid(column=4, row=2, padx=5, pady=5, sticky="nsew")
        self.buttonDOT = ctk.CTkButton(self.frame_buttons, width=75, height=55, text=".", command=lambda: self.insertar("."))
        self.buttonDOT.grid(column=4, row=3, padx=5, pady=5, sticky="nsew")

        #BOTONES EN LA SEXTA COLUMNA
        self.button9 = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="9", command=lambda: self.insertar("9"))
        self.button9.grid(column=5, row=0, padx=5, pady=5, sticky="nsew")
        self.button6 = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="6", command=lambda: self.insertar("6"))
        self.button6.grid(column=5, row=1, padx=5, pady=5, sticky="nsew")
        self.button3 = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="3", command=lambda: self.insertar("3"))
        self.button3.grid(column=5, row=2, padx=5, pady=5, sticky="nsew")

        #BOTONES EN LA SEPTIMA COLUMNA
        self.buttondiv = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="/", command=lambda: self.insertar("/"))
        self.buttondiv.grid(column=6, row=0, padx=(5, 45), pady=5, sticky="nsew")
        self.buttonmul = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="*", command=lambda: self.insertar("*"))
        self.buttonmul.grid(column=6, row=1, padx=(5, 45), pady=5, sticky="nsew")
        self.buttonminus = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="-", command=lambda: self.insertar("-"))
        self.buttonminus.grid(column=6, row=2, padx=(5, 45), pady=5, sticky="nsew")
        self.buttonplus = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="+", command=lambda: self.insertar("+"))
        self.buttonplus.grid(column=6, row=3, padx=(5, 45), pady=5, sticky="nsew")

        #BOTONES EN LA OCTAVA COLUMNA
        self.buttondeleteall = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="deleteall", command=lambda: self.insertar("deleteall"))
        self.buttondeleteall.grid(column=7, row=0, padx=5, pady=5, sticky="nse")
        self.buttonequals = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="=", command=lambda: self.insertar("="))
        self.buttonequals.grid(column=7, row=1, padx=5, pady=5, sticky="nse")
        self.buttondelete = ctk.CTkButton(self.frame_buttons, width=75, height=55, text="⌫", command=lambda: self.insertar("delete"))
        self.buttondelete.grid(column=7, row=2, padx=5, pady=5, sticky="nse")
        self.buttonresult = ctk.CTkButton(self.frame_buttons, width=125, height=55, text="↵", command=self.llamadaModules)
        self.buttonresult.grid(column=7, row=3, padx=5, pady=5, sticky="nsew")