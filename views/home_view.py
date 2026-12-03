from models.login_model import User
from models.ingreso_model import IngresoModel
from views.admin_view import AdminView
from views.ingresos_view import IngresosView
from views.egresos_view import EgresosView
from views.parametros_view import ParametrosView
from views.cambiar_pass_view import CambiarPassView
from views.exportar_db_view import ExportarDBView
from views.toast import mostrar_toast
from views.dialogo import confirmar, avisar
from views.ventana import estilizar_ventana
import customtkinter as ctk
from styles import theme


class DashboardVentana:
    def __init__(self, root, nombre_usuario):
        self.root = root
        self.root.title("Panel Principal - VEPO")
        self.root.geometry("1280x720")
        self.root.after(50, lambda: self.root.state("zoomed"))
        self.root.resizable(True, True)
        self.root.configure(fg_color=theme.COLOR_FONDO)

        self.nombre_usuario = nombre_usuario
        self.id_employee = IngresoModel.obtener_id_employee_por_username(nombre_usuario)
        self.es_admin = User.obtener_rol_por_username(nombre_usuario) == 1
        self.sidebar_visible = False

        self._construir_header()
        self._construir_cuerpo()
        self.mostrar_vista("ingresos")
        self.root.after(
            400,
            lambda: mostrar_toast(self.root, f"¡Hola {self.nombre_usuario}! Acceso concedido."),
        )
        estilizar_ventana(self.root)
        

    def _construir_header(self):

        fuente_nav = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")

        top_bar = ctk.CTkFrame(
            self.root, height=56, corner_radius=0,
            fg_color=theme.COLOR_FONDO,
        )
        top_bar.pack(side="top", fill="x")
        top_bar.pack_propagate(False)

        linea = ctk.CTkFrame(
            self.root, height=1, corner_radius=0,
            fg_color=theme.COLOR_BORDE_SUAVE,
        )
        linea.pack(side="top", fill="x")

        ctk.CTkButton(
            top_bar, text="☰", width=40, height=36, corner_radius=8,
            font=ctk.CTkFont(size=20, weight="bold"),
            fg_color="transparent", text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            command=self.toggle_sidebar,
        ).pack(side="left", padx=(15, 5))

        ctk.CTkLabel(
            top_bar, text="VEPO",
            font=ctk.CTkFont(family=theme.FUENTE, size=22, weight="bold"),
            text_color=theme.COLOR_TEXTO,
        ).pack(side="left", padx=(5, 25))

        for texto, vista in [
            ("Ingresos", "ingresos"),
            ("Egresos", "egresos"),
            ("Parámetros", "parametros"),
        ]:
            ctk.CTkButton(
                top_bar, text=texto, width=100, height=36, corner_radius=8,
                font=fuente_nav, fg_color="transparent",
                text_color=theme.COLOR_TEXTO,
                hover_color=theme.COLOR_HOVER_SUAVE,
                command=lambda v=vista: self.mostrar_vista(v),
            ).pack(side="left", padx=3)

        ctk.CTkLabel(
            top_bar, text=f"Usuario: {self.nombre_usuario}",
            font=ctk.CTkFont(family=theme.FUENTE, size=14),
            text_color=theme.COLOR_TEXTO,
        ).pack(side="right", padx=20)

    def _construir_cuerpo(self):
        fuente_menu = ctk.CTkFont(family=theme.FUENTE, size=14)

        self.body_container = ctk.CTkFrame(
            self.root, corner_radius=0, fg_color=theme.COLOR_FONDO,
        )
        self.body_container.pack(fill="both", expand=True)

        self.sidebar = ctk.CTkFrame(
            self.body_container, width=250, corner_radius=0,
            fg_color=theme.COLOR_TARJETA,
        )

        ctk.CTkLabel(
            self.sidebar, text="OPCIONES",
            font=ctk.CTkFont(family=theme.FUENTE, size=12, weight="bold"),
            text_color=theme.COLOR_TEXTO_SUAVE,
        ).pack(anchor="w", padx=20, pady=(25, 10))

        opciones = [
            ("Administrar Usuarios", self.abrir_admin,
             theme.COLOR_TEXTO if self.es_admin else theme.COLOR_TEXTO_SUAVE),
            ("Cambiar Contraseña", self.abrir_cambiar_contrasena, theme.COLOR_TEXTO),
            ("Exportar Base de Datos", self.abrir_exportar_db, theme.COLOR_TEXTO),
            ("Cerrar Sesión", self.cerrar_sesion, theme.COLOR_PELIGRO),
        ]

        for texto, accion, color in opciones:
            ctk.CTkButton(
                self.sidebar, text=texto, height=40, corner_radius=8,
                anchor="w", font=fuente_menu, fg_color="transparent",
                text_color=color, hover_color=theme.COLOR_HOVER_SUAVE,
                command=accion,
            ).pack(fill="x", padx=10, pady=2)

        self.content_area = ctk.CTkFrame(
            self.body_container, corner_radius=0, fg_color=theme.COLOR_FONDO,
        )
        self.content_area.pack(side="right", fill="both", expand=True)
        self.content_area.bind("<Button-1>", self.cerrar_sidebar_si_click_fuera)

    def toggle_sidebar(self):
        if self.sidebar_visible:
            self.sidebar.pack_forget()
            self.sidebar_visible = False
        else:
            self.sidebar.pack(side="left", fill="y", before=self.content_area)
            self.sidebar.pack_propagate(False)
            self.sidebar_visible = True

    def cerrar_sidebar_si_click_fuera(self, event=None):
        if self.sidebar_visible:
            self.toggle_sidebar()

    def abrir_admin(self):
        if not self.es_admin:
            avisar(self.root, "Acceso Denegado", "No tienes permisos para acceder a esta sección.", tipo="error")
            return
        self.root.withdraw()
        AdminView(self.root, self.id_employee)

    def abrir_cambiar_contrasena(self):
        self.cerrar_sidebar_si_click_fuera()
        CambiarPassView(self.root, self.nombre_usuario)

    def abrir_exportar_db(self):
        self.cerrar_sidebar_si_click_fuera()
        ExportarDBView(self.root)

    def cerrar_sesion(self):
        if confirmar(self.root,"Cerrar Sesión", "¿Estás seguro de que deseas cerrar la sesión?",
                     texto_si="Cerrar sesión", texto_no="Cancelar",
                ):
            self.root.destroy()
            from views.login_view import LoginVentana
            root_login = ctk.CTk()
            LoginVentana(root_login)
            root_login.after(400, lambda: mostrar_toast(root_login, "Sesión cerrada"))
            root_login.mainloop()

    def mostrar_vista(self, tipo):
        self.cerrar_sidebar_si_click_fuera()
        for widget in self.content_area.winfo_children():
            widget.destroy()

        if tipo == "ingresos":
            vista = IngresosView(self.content_area, self.nombre_usuario, self.id_employee)
        elif tipo == "egresos":
            vista = EgresosView(self.content_area, self.nombre_usuario, self.id_employee)
        elif tipo == "parametros":
            vista = ParametrosView(self.content_area, self.id_employee)
        else:
            return

        vista.pack(fill="both", expand=True)