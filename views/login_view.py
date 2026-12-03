import tkinter as tk
import customtkinter as ctk
from views.dialogo import avisar 
from models.login_model import User
from views.ventana import estilizar_ventana
from views.home_view import DashboardVentana
from styles import theme 

class LoginVentana:

    def __init__(self, root):
        self.root = root
        self.root.title("Acceso al Sistema")
        self.root.geometry("1100x650")
        self.root.configure(fg_color=theme.COLOR_FONDO)
        self.root.resizable(False, False)

        self._crear_interfaz()
        estilizar_ventana(self.root)

    def _crear_interfaz(self):


        frame_der = ctk.CTkFrame(
            self.root, width=420, corner_radius=0, fg_color=theme.COLOR_FONDO
        )
        frame_der.pack(side="right", fill="y")
        frame_der.pack_propagate(False)

        ctk.CTkFrame(
            self.root, width=2, corner_radius=0, fg_color=theme.COLOR_BORDE
        ).pack(side="right", fill="y")

        frame_izq = ctk.CTkFrame(
            self.root, corner_radius=0, fg_color=theme.COLOR_FONDO
        )
        frame_izq.pack(side="left", fill="both", expand=True)

        esc = frame_izq._get_widget_scaling()

        canvas = tk.Canvas(
            frame_izq, width=int(500 * esc), height=int(500 * esc),
            bg=theme.COLOR_FONDO, highlightthickness=0,
        )
        canvas.create_oval(
            int(20 * esc), int(20 * esc), int(400 * esc), int(400 * esc),
            outline=theme.COLOR_DECORACION, width=int(40 * esc),
        )
        canvas.create_oval(
            int(250 * esc), int(250 * esc), int(480 * esc), int(480 * esc),
            outline=theme.COLOR_DECORACION, width=int(20 * esc),
        )
        canvas.place(relx=0.8, rely=0.5, anchor="center")

        ctk.CTkLabel(
            frame_izq, text="PLATAFORMA DE OPERACIÓN",
            font=ctk.CTkFont(family=theme.FUENTE, size=12, weight="bold"),
            text_color=theme.COLOR_TEXTO_SUAVE,
        ).pack(anchor="w", padx=40, pady=(40, 0))

        ctk.CTkLabel(
            frame_izq, text="VEPO",
            font=ctk.CTkFont(family=theme.FUENTE, size=44, weight="bold"),
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", padx=40)

        ctk.CTkLabel(
            frame_izq, text="CONTROL OPERACIONAL\nDEL SISTEMA",
            font=ctk.CTkFont(family=theme.FUENTE, size=22, weight="bold"),
            text_color=theme.COLOR_TEXTO, justify="left",
        ).pack(anchor="w", padx=40)

        pie = ctk.CTkFrame(frame_izq, fg_color="transparent")
        pie.pack(side="bottom", fill="x", padx=40, pady=30)

        fuente_pie = ctk.CTkFont(family=theme.FUENTE, size=12, weight="bold")
        for texto in ["01 / ACCESO", "02 / VENTAS", "03 / PARÁMETROS"]:
            col = ctk.CTkFrame(pie, fg_color="transparent")
            col.pack(side="left", expand=True, fill="x", padx=5)

            ctk.CTkFrame(
                col, height=2, corner_radius=0, fg_color=theme.COLOR_BORDE
            ).pack(fill="x")

            ctk.CTkLabel(
                col, text=texto, font=fuente_pie, text_color=theme.COLOR_TEXTO
            ).pack(anchor="w", pady=(8, 0))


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
            avisar(self.root,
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
            avisar(self.root,
                "Error de Acceso", "Usuario o contraseña incorrectos.", tipo="error"
            )

    def _abrir_dashboard(self, nombre_completo):
        self.root.destroy()
        root_dashboard = ctk.CTk()
        DashboardVentana(root_dashboard, nombre_completo)
        root_dashboard.mainloop()
