import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from models.login_model import User
from views.home_view import DashboardVentana
from styles import theme 

class LoginVentana:

    def __init__(self, root):
        self.root = root
        self.root.title("Acceso al Sistema")
        self.root.geometry("1100x650")
        self.root.configure(bg=theme.COLOR_FONDO)
        self.root.resizable(False, False)

        self._crear_interfaz()

    def _crear_interfaz(self):

        frame_der = tk.Frame(self.root, width=420, bg=theme.COLOR_FONDO)
        frame_der.pack(side="right", fill="y")
        frame_der.pack_propagate(False)

        linea = tk.Frame(self.root, width=2, bg=theme.COLOR_BORDE)
        linea.pack(side="right", fill="y")

        frame_izq = tk.Frame(self.root, bg=theme.COLOR_FONDO)
        frame_izq.pack(side="left", fill="both", expand=True)

        lbl_etiqueta = tk.Label(
            frame_izq,
            text="CONTROL OPERATIVO / PURIFICADORA",
            font=(theme.FUENTE, 9, "bold"),
            fg=theme.COLOR_TEXTO_SUAVE,
            bg=theme.COLOR_FONDO
        )
        lbl_etiqueta.pack(anchor="w", padx=40, pady=(40, 0))

        lbl_vepo = tk.Label(
                frame_izq,
                text="VEPO",
                font=(theme.FUENTE, 32, "bold"),
                fg=theme.COLOR_TEXTO,
                bg=theme.COLOR_FONDO
            )
        lbl_vepo.pack(anchor="w", padx=40)


        marco = tk.Frame(frame_der, bg=theme.COLOR_TARJETA)
        marco.place(relx=0.5, rely=0.5, anchor="center", width=340, height=430)
       
        lbl_titulo = tk.Label(
            marco, text="Iniciar Sesión", bg=theme.COLOR_TARJETA, font=(theme.FUENTE, 16, "bold")
        )
        lbl_titulo.pack(pady=25)

        lbl_usuario = tk.Label(
            marco, text="Usuario:",bg=theme.COLOR_TARJETA, font=(theme.FUENTE, 12))
        lbl_usuario.pack(anchor="w", padx=50, pady=(5, 2))

        self.entry_usuario = tk.Entry(marco, font=(theme.FUENTE, 11), relief="flat", highlightthickness=1,highlightbackground=theme.COLOR_BORDE ,highlightcolor=theme.COLOR_BOTON)
        self.entry_usuario.pack(fill="x", padx=50,ipady=6)

        lbl_pass = tk.Label(marco, text="Contraseña:",bg=theme.COLOR_TARJETA,
                            font=(theme.FUENTE, 12))
        lbl_pass.pack(anchor="w", padx=50, pady=(15,2))

        self.entry_pass = tk.Entry(marco, font=(theme.FUENTE, 11), relief="flat",
            highlightthickness=1, highlightbackground= theme.COLOR_BORDE ,highlightcolor=theme.COLOR_BOTON, show="*")
        self.entry_pass.pack(fill="x", padx=50, ipady=6)

        btn_ingresar = tk.Button(
            marco,
            text="Entrar",
            font=(theme.FUENTE, 12, "bold"),
            bg=theme.COLOR_BOTON,
            fg="white",
            cursor="hand2",
            relief="flat",
            highlightthickness=1,
            highlightbackground=theme.COLOR_BORDE,
            activebackground=theme.COLOR_BOTON_HOVER,
            highlightcolor=theme.COLOR_BOTON,
            command=self._validar_login,
        )
        btn_ingresar.pack(fill="x", padx=50, pady=30, ipady=6)

    def _validar_login(self):
        usuario_texto = self.entry_usuario.get().strip()
        pass_texto = self.entry_pass.get().strip()

        if not usuario_texto or not pass_texto:
            messagebox.showwarning(
                "Campos Vacíos", "Por favor ingresa usuario y contraseña."
            )
            return

        usuario_obj = User(usuario_texto, pass_texto)
        datos_usuario = usuario_obj.auth()

        if datos_usuario:
            id_emp = datos_usuario.get('id_employee')
            nombre_usuario = datos_usuario.get('username', 'Usuario')

            # Registrar en el historial únicamente si las credenciales son válidas
            usuario_obj.logeo_historial(id_emp, nombre_usuario)

            messagebox.showinfo(
                "Bienvenido", f"¡Hola {nombre_usuario}! Acceso concedido."
            )
            self._abrir_dashboard(nombre_usuario)
        else:
            messagebox.showerror(
                "Error de Acceso", "Usuario o contraseña incorrectos."
            )

    def _abrir_dashboard(self, nombre_completo):
        self.root.destroy()
        root_dashboard = tk.Tk()
        DashboardVentana(root_dashboard, nombre_completo)
        root_dashboard.mainloop()
