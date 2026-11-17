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


        marco = tk.Frame(frame_der, bg=theme.COLOR_TARJETA,highlightbackground=theme.COLOR_BORDE, highlightthickness=2)
        marco.place(relx=0.5, rely=0.5, anchor="center", width=340, height=380)

        lbl_acceso= tk.Label(
                    marco,
                    text="ACCESO AL SISTEMA",
                    font=(theme.FUENTE, 9, "bold"),
                    fg= theme.COLOR_TEXTO_SUAVE,
                    bg=theme.COLOR_TARJETA
                )
        lbl_acceso.pack(anchor="w", padx=30, pady=(20,0))
       
        lbl_titulo = tk.Label(
            marco, text="Iniciar Sesión", bg=theme.COLOR_TARJETA, font=(theme.FUENTE, 16, "bold")
        )
        lbl_titulo.pack(anchor="w", padx=30,pady=(0,20))
 
        lbl_usuario = tk.Label(
            marco, text="Usuario:",bg=theme.COLOR_TARJETA, font=(theme.FUENTE, 12, "bold"))
        lbl_usuario.pack(anchor="w", padx=30, pady=(10, 5))

        caja_usuario = tk.Frame(marco, bg="white",
                        highlightbackground=theme.COLOR_BORDE,
                        highlightthickness=1)
        caja_usuario.pack(fill="x", padx=30)

        self.entry_usuario = tk.Entry(
                caja_usuario,
                font=(theme.FUENTE, 11),
                relief="flat",
                bd=0,
                highlightthickness=0
            )
        self.entry_usuario.pack(fill="x", padx=10, ipady=10)

        lbl_pass = tk.Label(marco, text="Contraseña:",bg=theme.COLOR_TARJETA,
                            font=(theme.FUENTE, 12,"bold"))
        lbl_pass.pack(anchor="w", padx=30, pady=(10,5))

        caja_pass = tk.Frame(marco, bg="white",
                             highlightbackground=theme.COLOR_BORDE,
                             highlightthickness=1)
        caja_pass.pack(fill="x", padx=30)

        self.btn_ver = tk.Button(
            caja_pass,
            text="VER",
            font=(theme.FUENTE, 9, "bold"),
            bg="white",
            fg=theme.COLOR_TEXTO,
            relief="flat",
            bd=0,
            cursor="hand2",
            command=self._toggle_pass
        )
        self.btn_ver.pack(side="right", fill="y", padx=10)

        self.entry_pass = tk.Entry(
            caja_pass,
            font=(theme.FUENTE, 11),
            relief="flat",
            bd=0,
            highlightthickness=0,
            show="*"
        )
        self.entry_pass.pack(side="left", fill="x", expand=True, padx=(10, 0), ipady=10)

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
        btn_ingresar.pack(fill="x", padx=50, pady=(20,0), ipady=5)

    def _toggle_pass(self):
        if self.entry_pass.cget("show") == "*":
            self.entry_pass.config(show="")
            self.btn_ver.config(text="OCULTAR")
        else:
            self.entry_pass.config(show="*")
            self.btn_ver.config(text="VER")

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
