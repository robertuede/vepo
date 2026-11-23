import tkinter as tk
from tkinter import messagebox
from models.login_model import User
from models.ingreso_model import IngresoModel
from views.admin_view import AdminView
from views.ingresos_view import IngresosView
from views.egresos_view import EgresosView
from views.parametros_view import ParametrosView
from views.cambiar_pass_view import CambiarPassView
from views.exportar_db_view import ExportarDBView


class DashboardVentana:
    def __init__(self, root, nombre_usuario):
        self.root = root
        self.root.title("Panel Principal - VEPO")
        self.root.geometry("1280x720")
        self.root.resizable(True, True)
        self.root.config(bg="#2b2b2b")

        self.nombre_usuario = nombre_usuario
        self.id_employee = IngresoModel.obtener_id_employee_por_username(nombre_usuario)
        self.es_admin = User.obtener_rol_por_username(nombre_usuario) == 1
        self.sidebar_visible = False

        self._construir_header()
        self._construir_cuerpo()
        self.mostrar_vista("ingresos")

    def _construir_header(self):
        top_bar = tk.Frame(self.root, bg="#1e1e1e", height=50)
        top_bar.pack(side="top", fill="x")
        top_bar.pack_propagate(False)

        tk.Button(
            top_bar,
            text="☰",
            font=("Helvetica", 16, "bold"),
            bg="#1e1e1e",
            fg="white",
            bd=0,
            activebackground="#333333",
            activeforeground="white",
            cursor="hand2",
            command=self.toggle_sidebar,
        ).pack(side="left", padx=(10, 5))

        tk.Label(
            top_bar,
            text="vepo",
            font=("Comic Sans MS", 14, "bold"),
            fg="white",
            bg="#1e1e1e",
        ).pack(side="left", padx=10)

        for texto, vista, color in [
            ("Ingresos", "ingresos", "#4CAF50"),
            ("Egresos", "egresos", "#FF9800"),
            ("Parámetros", "parametros", "#25E6A0"),
        ]:
            tk.Button(
                top_bar,
                text=texto,
                font=("Helvetica", 10, "bold"),
                bg=color,
                fg="black",
                cursor="hand2",
                bd=0,
                padx=12,
                pady=3,
                command=lambda v=vista: self.mostrar_vista(v),
            ).pack(side="left", padx=5)

        tk.Label(
            top_bar,
            text=f"Usuario: {self.nombre_usuario}",
            font=("Helvetica", 10),
            fg="#cccccc",
            bg="#1e1e1e",
        ).pack(side="right", padx=15)

    def _construir_cuerpo(self):
        self.body_container = tk.Frame(self.root, bg="#2b2b2b")
        self.body_container.pack(fill="both", expand=True)

        self.sidebar = tk.Frame(self.body_container, bg="#1e1e1e", width=220)
        tk.Label(
            self.sidebar,
            text="OPCIONES",
            font=("Helvetica", 11, "bold"),
            fg="#888888",
            bg="#1e1e1e",
        ).pack(anchor="w", padx=15, pady=(20, 10))

        tk.Button(
            self.sidebar,
            text="👥  Administrar Usuarios",
            font=("Helvetica", 10),
            bg="#1e1e1e",
            fg="white" if self.es_admin else "#666666",
            bd=0,
            anchor="w",
            padx=15,
            pady=10,
            cursor="hand2" if self.es_admin else "arrow",
            command=self.abrir_admin,
        ).pack(fill="x")

        tk.Button(
            self.sidebar,
            text="🔑  Cambiar Contraseña",
            font=("Helvetica", 10),
            bg="#1e1e1e",
            fg="white",
            bd=0,
            anchor="w",
            padx=15,
            pady=10,
            cursor="hand2",
            activebackground="#333333",
            activeforeground="white",
            command=self.abrir_cambiar_contrasena,
        ).pack(fill="x")

        tk.Button(
            self.sidebar,
            text="💾  Exportar Base de Datos",
            font=("Helvetica", 10),
            bg="#1e1e1e",
            fg="white",
            bd=0,
            anchor="w",
            padx=15,
            pady=10,
            cursor="hand2",
            activebackground="#333333",
            activeforeground="white",
            command=self.abrir_exportar_db,
        ).pack(fill="x")

        tk.Button(
            self.sidebar,
            text="🚪  Cerrar Sesión",
            font=("Helvetica", 10, "bold"),
            bg="#1e1e1e",
            fg="#f44336",
            bd=0,
            anchor="w",
            padx=15,
            pady=10,
            cursor="hand2",
            command=self.cerrar_sesion,
        ).pack(fill="x")

        self.content_area = tk.Frame(self.body_container, bg="#2b2b2b")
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
            messagebox.showerror("Acceso Denegado", "No tienes permisos para acceder a esta sección.")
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
        if messagebox.askyesno("Cerrar Sesión", "¿Estás seguro de que deseas cerrar la sesión?"):
            self.root.destroy()
            from views.login_view import LoginVentana
            root_login = tk.Tk()
            LoginVentana(root_login)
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