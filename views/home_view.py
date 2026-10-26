import tkinter as tk
from tkinter import ttk
import os
from PIL import Image, ImageTk


class DashboardVentana:
    def __init__(self, root, nombre_usuario):
        self.root = root
        self.root.title("Panel Principal - Ejemplo OptionMenu")
        self.root.geometry("650x300")

        # Mensaje superior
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

        # 1. Variable que almacena la opción seleccionada
        self.variable_opcion = tk.StringVar(self.root)
        self.variable_opcion.set("Opción 1")  # Valor inicial

        # 2. Lista de opciones
        opciones = ["Opción 1", "Opción 2", "Opción 3"]

        # 3. Crear el OptionMenu (reemplazando .grid por .pack)
        self.desplegable = tk.OptionMenu(
            main_container,
            self.variable_opcion,
            *opciones,
            command=self.al_seleccionar_opcion
        )
        self.desplegable.pack(padx=20, pady=10)

    def al_seleccionar_opcion(self, opcion):
        """Se ejecuta automáticamente cuando cambia la selección del menú."""
        print("Cambiaste a:", opcion)
