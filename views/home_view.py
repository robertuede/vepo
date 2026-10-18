import tkinter as tk
from tkinter import ttk
import os
from PIL import Image, ImageTk


class DashboardVentana:
    def __init__(self, root, nombre_usuario):
        self.root = root
        self.root.title("Panel Principal")

        self.root.geometry("650x300")

        lbl_mensaje = tk.Label(
            self.root,
            text=f"¡Bienvenido/a al Sistema! | Usuario: {nombre_usuario}",
            font=("Helvetica", 10, "bold"),
            justify="center",
            pady=5
        )
        lbl_mensaje.pack()

        main_container = tk.Frame(self.root)
        main_container.pack(fill="both", expand=True, padx=10, pady=5)
