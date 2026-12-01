"""
MÓDULO PRINCIPAL

Este archivo se encarga en la apertura de la página principal, junto
con la administración de las diferentes opciones del programa
"""
import customtkinter as ctk
from gui.algebra import Algebra
from gui.matrices import Matrices
from gui.graficas import Graficas
from gui.conicas import Conicas
from gui.limites import Limites

#Inicia el programa en sistema blanco junto con colores secundarios en un azul oscuro
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("dark-blue")

class App(ctk.CTk):
    """
    CLASE DE APP (PRINCIPAL)

    Hereda de ctk.CTK para crear un programa en formato de grid (cuadrilla)

    - Fila 1: Header
    - Fila 2: Botones para la navegación
    - Fila 3: Pagina principal (para cambiar entre modos)
    """
    def __init__(self):
        """Inicializa el programa completo"""
        super().__init__()

        #inicialización de la ventana
        self.title("Hi World") #todo poner titulo a esta mierda
        self.geometry("1366x768")
        self.minsize(1024, 576)

        #llamada a función para la creación del "header"
        self.Header()

        #Inicialización de los botones de navegación
        self.button = ctk.CTkSegmentedButton(
            self,
            values=["Algebra", "matrices", "graficas", "conicas", "limites"],
            command=self.change_module,
        )
        self.button.grid(column=0, row=1, padx=10, pady=(10, 5), sticky="nsew")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)

        #Inicialización del frame de bienvenida
        #Que posteriormente cambiaremos para mostrar las distintas vistas
        self.main_frame = ctk.CTkFrame(self, corner_radius=10)
        self.main_frame.grid(column=0, row=2, sticky="nsew")
        self.main_frame.grid_rowconfigure(0, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_message = ctk.CTkLabel(
            self.main_frame,
            text="Selecciona un modulo en el panel de arriba para empezar",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.main_message.grid(column=0,row=0,sticky="nsew")

    def Header(self):
        """
        FUNCIÓN HEADER
        Crea la parte que siempre se verá sin importar la vista puesta
        Contiene el nombre del programa junto con botones para el cambio de tema
        """
        self.header = ctk.CTkFrame(
            self,
            height=70,
            corner_radius=0
        )
        self.header.grid(column=0, row=0, sticky="nsew")
        self.logo_label = ctk.CTkLabel(self.header, text="nigga", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(column=0, row=0, padx=10, pady=(10, 5), sticky="nsw")
        self.header.grid_columnconfigure(0, weight=1)

        #Creación del botón para el cambio de tema
        self.box_lightdark = ctk.CTkSegmentedButton(
            self.header,
            values=["LightMode", "DarkMode"],
            command=self.change_bg
        )

        bg_predetermined = ctk.get_appearance_mode()

        if bg_predetermined == "Dark":
            bg_predetermined = "DarkMode"
        else:
            bg_predetermined = "LightMode"

        self.box_lightdark.set(bg_predetermined)
        self.box_lightdark.grid(column=2, row=0, padx=10, pady=10, sticky="nse")


    def change_module(self, values):
        """
        Borra la página actual y renderiza la seleccionada

        :param values: Página seleccionada en el segmentedButton (navegación)
        :return: None
        """
        #Cada vez que se manda a llamar la función se borra la página actual
        if self.main_frame is not None:
            self.main_frame.destroy()

        if values == "Algebra":
            self.main_frame = Algebra(self, corner_radius=10)
        elif values == "matrices":
            self.main_frame = Matrices(self, corner_radius=10)
        elif values == "graficas":
            self.main_frame = Graficas(self, corner_radius=10)
        elif values == "conicas":
            self.main_frame = Conicas(self, corner_radius=10)
        elif values == "limites":
            self.main_frame = Limites(self, corner_radius=10)
        else:
            self.main_frame = ctk.CTkFrame(self, corner_radius=10)
            self.main_frame.grid_rowconfigure(0, weight=1)
            self.main_frame.grid_columnconfigure(0, weight=1)

            msg = ctk.CTkLabel(
                self.main_frame,
                text=f"Módulo activo: {values} (En construcción)",
                font=ctk.CTkFont(size=20, weight="bold")
            )
            msg.grid(column=0, row=0, sticky="nsew")

        self.main_frame.grid(column=0, row=2, padx=10, pady=(10, 20), sticky="nsew")

    def change_bg(self, values):
        """
        Aplica el tema seleccionado en el botón
        :param values: Tema seleccionado en el botón
        :return: None
        """
        if values=="LightMode":
            ctk.set_appearance_mode("light")
        else:
            ctk.set_appearance_mode("dark")

#Punto de entrada de la ejecución del programa
if __name__ == "__main__":
    app = App()
    app.mainloop()