import os
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


class DashboardVentana:

    def __init__(self, root, nombre_usuario):
        self.root = root
        self.root.title("Panel Principal - Ejemplo OptionMenu")
        self.root.geometry("1920x1080")
        self.root.resizable(True, True)
        self.root.config(bg="#2b2b2b")  # Fondo oscuro general

        # ==========================================================
        # BARRA SUPERIOR (Contiene navegación y cerrar sesión)
        # ==========================================================
        top_bar = tk.Frame(self.root, bg="#2b2b2b")
        top_bar.pack(side="top", fill="x", padx=15, pady=10)

        # Contenedor izquierdo dentro de la barra (para apilar "vepo" y el mensaje)
        left_titles_frame = tk.Frame(top_bar, bg="#2b2b2b")
        left_titles_frame.pack(side="left", anchor="nw")

        # Botones de navegación para cambiar vistas
        btn_ingresos = tk.Button(
            top_bar, text="Ingresos", font=("Helvetica", 10, "bold"),
            bg="#4CAF50", fg="black", cursor="hand2", 
            command=lambda: self.mostrar_vista("ingresos")
        )
        btn_ingresos.pack(side="left", padx=5)

        btn_egresos = tk.Button(
            top_bar, text="Egresos", font=("Helvetica", 10, "bold"),
            bg="#FF9800", fg="black", cursor="hand2", 
            command=lambda: self.mostrar_vista("egresos")
        )
        btn_egresos.pack(side="left", padx=5)

        lbl_vepo = tk.Label(
            left_titles_frame,
            text="vepo",
            font=("Comic Sans MS", 10, "bold"),
            fg="white",
            bg="#2b2b2b",
            anchor="w",
        )
        lbl_vepo.pack(anchor="w")

        # Mensaje de bienvenida
        lbl_mensaje = tk.Label(
            left_titles_frame,
            text=f"¡Bienvenido al Sistema! | Usuario: {nombre_usuario}",
            font=("Helvetica", 10, "bold"),
            fg="white",
            bg="#2b2b2b",
            anchor="w",
        )
        lbl_mensaje.pack(anchor="w", pady=(2, 0))

        # Botón cerrar sesión (Alineado a la derecha en la barra superior)
        btn_cerrar_sesion = tk.Button(
            top_bar,
            text="Cerrar Sesión",
            font=("Helvetica", 11, "bold"),
            bg="#f44336",
            fg="white",
            cursor="hand2",
            command=self.cerrar_sesion,
        )
        btn_cerrar_sesion.pack(side="right", anchor="ne")

        # ==========================================================
        # CONTENEDOR PRINCIPAL (Donde cambian dinámicamente las vistas)
        # ==========================================================
        self.content_area = tk.Frame(self.root, bg="#2b2b2b")
        self.content_area.pack(fill="both", expand=True, padx=10, pady=10)

        # Cargar la vista por defecto al iniciar
        self.mostrar_vista("ingresos")

    def al_seleccionar_opcion(self, opcion):
        """Se ejecuta automáticamente cuando cambia la selección del menú."""
        print("Cambiaste a:", opcion)

    def cerrar_sesion(self):
        if messagebox.askyesno(
            "Cerrar Sesión", "¿Estás seguro de que deseas cerrar la sesión?"
        ):
            self.root.destroy()
            from views.login_view import LoginVentana
            root_login = tk.Tk()
            LoginVentana(root_login)
            root_login.mainloop()

    def mostrar_vista(self, tipo):
        """Limpia el contenedor central y carga la vista seleccionada."""
        for widget in self.content_area.winfo_children():
            widget.destroy()

        if tipo == "ingresos":
            self.construir_vista_ingresos()
        elif tipo == "egresos":
            self.construir_vista_egresos()

    def construir_vista_ingresos(self):
        """Diseño exclusivo para la vista de Ingresos"""
        lbl_titulo = tk.Label(
            self.content_area, text="Gestión de Ingresos", 
            font=("Helvetica", 16, "bold"), fg="white", bg="#2b2b2b"
        )
        lbl_titulo.pack(pady=10)

        lbl_info = tk.Label(
            self.content_area, text="Aquí van los registros y formularios de ingresos.", 
            font=("Helvetica", 11), fg="#cccccc", bg="#2b2b2b"
        )
        lbl_info.pack(pady=5)

        # Ejemplo de OptionMenu dentro de la vista de ingresos
        self.variable_opcion = tk.StringVar(self.content_area)
        self.variable_opcion.set("Opción 1")
        opciones = ["Opción 1", "Opción 2", "Opción 3"]
        
        self.desplegable = tk.OptionMenu(
            self.content_area,
            self.variable_opcion,
            *opciones,
            command=self.al_seleccionar_opcion,
        )
        self.desplegable.pack(padx=20, pady=10)

    def construir_vista_egresos(self):
        """Diseño exclusivo para la vista de Egresos"""
        lbl_titulo = tk.Label(
            self.content_area, text="Gestión de Egresos", 
            font=("Helvetica", 16, "bold"), fg="white", bg="#2b2b2b"
        )
        lbl_titulo.pack(pady=10)

        lbl_info = tk.Label(
            self.content_area, text="Aquí van los registros y formularios de egresos.", 
            font=("Helvetica", 11), fg="#cccccc", bg="#2b2b2b"
        )
        lbl_info.pack(pady=5)