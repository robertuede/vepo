import os
import tkinter as tk
import customtkinter as ctk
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

        canvas = tk.Canvas(frame_izq, width=500, height=500,
                   bg=theme.COLOR_FONDO, highlightthickness=0)
        canvas.create_oval(20, 20, 400, 400, outline=theme.COLOR_DECORACION, width=40)
        canvas.create_oval(250, 250, 480, 480, outline=theme.COLOR_DECORACION, width=20)
        canvas.place(relx=0.8, rely=0.5, anchor="center")
        tk.Misc.lower(canvas)
        

        lbl_plataforma = tk.Label(
                    frame_izq,
                    text = "PLATAFORMA DE OPERACIÓN",
                    font = (theme.FUENTE, 9, "bold"),
                    fg=theme.COLOR_TEXTO_SUAVE,
                    bg = theme.COLOR_FONDO
                )
        lbl_plataforma.pack(anchor="w", padx=40, pady=(40,0) )


        lbl_vepo = tk.Label(
                frame_izq,
                text="VEPO",
                font=(theme.FUENTE, 32, "bold"),
                fg=theme.COLOR_TEXTO,
                bg=theme.COLOR_FONDO
            )
        lbl_vepo.pack(anchor="w", padx=40)


        lbl_titular = tk.Label (
            frame_izq,
            text="CONTROL OPERACIONAL\nDEL SISTEMA",
            font=(theme.FUENTE,16,"bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_FONDO,
            justify="left"
        )
        lbl_titular.pack(anchor="w",padx=40)

        pie = tk.Frame(frame_izq,bg=theme.COLOR_FONDO)
        pie.pack(side="bottom", fill="x", padx=40, pady=30)

        col1 = tk.Frame(pie, bg=theme.COLOR_FONDO)
        col1.pack(side="left", expand=True, fill="x", padx=5)

        linea1 = tk.Frame(col1, height=2, bg=theme.COLOR_BORDE)
        linea1.pack(fill="x")

        lbl_col1 = tk.Label(col1, text="01 / ACCESO", font=(theme.FUENTE, 9, "bold"),
                    fg=theme.COLOR_TEXTO, bg=theme.COLOR_FONDO)
        lbl_col1.pack(anchor="w", pady=(8, 0))

        col2 = tk.Frame(pie, bg=theme.COLOR_FONDO)
        col2.pack(side="left", expand=True, fill="x", padx=5)
        
        linea2 = tk.Frame(col2, height=2, bg=theme.COLOR_BORDE)
        linea2.pack(fill="x")
        
        lb2_col2 = tk.Label(col2, text="02 / VENTAS", font=(theme.FUENTE, 9, "bold"),
                    fg=theme.COLOR_TEXTO, bg=theme.COLOR_FONDO)
        lb2_col2.pack(anchor="w", pady=(8, 0))

        col3 = tk.Frame(pie, bg=theme.COLOR_FONDO)
        col3.pack(side="left", expand=True, fill="x", padx=5)
                
        linea3 = tk.Frame(col3, height=2, bg=theme.COLOR_BORDE)
        linea3.pack(fill="x")
                
        lb3_col3 = tk.Label(col3, text="03 / PARÁMETROS", font=(theme.FUENTE, 9, "bold"),
               fg=theme.COLOR_TEXTO, bg=theme.COLOR_FONDO)
        lb3_col3.pack(anchor="w", pady=(8, 0))


        fuente_chica = ctk.CTkFont(family=theme.FUENTE, size=11, weight="bold")
        fuente_label = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")
        fuente_titulo = ctk.CTkFont(family=theme.FUENTE, size=22, weight="bold")
        fuente_entry = ctk.CTkFont(family=theme.FUENTE, size=14)

        marco = ctk.CTkFrame(
            frame_der,
            width=340,
            height=360,
            corner_radius=16,
            fg_color=theme.COLOR_TARJETA,
            border_color=theme.COLOR_BORDE,
            border_width=1,
        )
        marco.place(relx=0.5, rely=0.5, anchor="center")
        marco.pack_propagate(False)

        lbl_acceso = ctk.CTkLabel(
            marco, text="ACCESO AL SISTEMA", font=fuente_chica,
            text_color=theme.COLOR_TEXTO_SUAVE,
        )
        lbl_acceso.pack(anchor="w", padx=30, pady=(25, 0))

        lbl_titulo = ctk.CTkLabel(
            marco, text="Iniciar Sesión", font=fuente_titulo,
            text_color=theme.COLOR_TEXTO,
        )
        lbl_titulo.pack(anchor="w", padx=30, pady=(0, 15))

        lbl_usuario = ctk.CTkLabel(
            marco, text="Usuario", font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        )
        lbl_usuario.pack(anchor="w", padx=30, pady=(5, 3))

        self.entry_usuario = ctk.CTkEntry(
            marco, height=40, corner_radius=8, font=fuente_entry,
            fg_color=theme.COLOR_CAMPO, border_color=theme.COLOR_BORDE, border_width=1,
            text_color=theme.COLOR_TEXTO, placeholder_text="Escribe tu usuario",
        )
        self.entry_usuario.pack(fill="x", padx=30)

        lbl_pass = ctk.CTkLabel(
            marco, text="Contraseña", font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        )
        lbl_pass.pack(anchor="w", padx=30, pady=(12, 3))

        caja_pass = ctk.CTkFrame(marco, fg_color="transparent")
        caja_pass.pack(fill="x", padx=30)

        self.entry_pass = ctk.CTkEntry(
            caja_pass, height=40, corner_radius=8, font=fuente_entry,
            fg_color=theme.COLOR_CAMPO, border_color=theme.COLOR_BORDE,border_width=1,
            text_color=theme.COLOR_TEXTO, placeholder_text="Escribe tu contraseña",
            show="*",
        )
        self.entry_pass.pack(side="left", fill="x", expand=True)

        self.btn_ver = ctk.CTkButton(
            caja_pass, text="VER", width=70, height=40, corner_radius=8,
            font=fuente_chica, fg_color="transparent",
            text_color=theme.COLOR_TEXTO, hover_color=theme.COLOR_HOVER_SUAVE,
            border_width=1, border_color=theme.COLOR_BORDE,
            command=self._toggle_pass,
        )
        self.btn_ver.pack(side="right", padx=(5, 0))

        btn_ingresar = ctk.CTkButton(
            marco, text="Entrar", height=44, corner_radius=10,
            font=ctk.CTkFont(family=theme.FUENTE, size=15, weight="bold"),
            fg_color=theme.COLOR_BOTON, hover_color=theme.COLOR_BOTON_HOVER,
            text_color="white", command=self._validar_login,
        )
        btn_ingresar.pack(fill="x", padx=30, pady=(25, 0))

    def _toggle_pass(self):
        if self.entry_pass.cget("show") == "*":
            self.entry_pass.configure(show="")
            self.btn_ver.configure(text="OCULTAR")
        else:
            self.entry_pass.configure(show="*")
            self.btn_ver.configure(text="VER")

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

        
            usuario_obj.logeo_historial(id_emp, nombre_usuario)

            
            self._abrir_dashboard(nombre_usuario)
        else:
            messagebox.showerror(
                "Error de Acceso", "Usuario o contraseña incorrectos."
            )

    def _abrir_dashboard(self, nombre_completo):
        self.root.destroy()
        root_dashboard = ctk.CTk()
        DashboardVentana(root_dashboard, nombre_completo)
        root_dashboard.mainloop()
