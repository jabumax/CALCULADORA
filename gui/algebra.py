import customtkinter as ctk

class Algebra(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.frame_algebra = ctk.CTkFrame(self, corner_radius=15)
        self.frame_algebra.pack(side="left", fill="both", expand=True, padx=10, pady=10)

