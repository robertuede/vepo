from tkinter import ttk
import customtkinter as ctk
from styles import theme
from views.ventana import estilizar_ventana
from controllers.corte_quincenal_controller import CorteQuincenalController


class CortesRegistradosView(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent, fg_color=theme.COLOR_TARJETA)
        self.title("Quincenas Registradas - VEPO")
        estilizar_ventana(self)
        self.geometry("720x420")
        self.minsize(660, 360)
        self.transient(parent.winfo_toplevel())
        self.protocol("WM_DELETE_WINDOW", self._cerrar)

        self._construir_ui()
        self._cargar_cortes()

        self.update_idletasks()
        top = parent.winfo_toplevel()
        x = top.winfo_rootx() + (top.winfo_width() - self.winfo_reqwidth()) // 2
        y = top.winfo_rooty() + (top.winfo_height() - self.winfo_reqheight()) // 2
        self.geometry(f"+{x}+{y}")

        self.after(150, self._tomar_foco)

    def _tomar_foco(self):
        if self.winfo_exists():
            self.grab_set()

    def _cerrar(self):
        parent = self.master
        self.destroy()
        if parent is not None and parent.winfo_exists():
            parent.grab_set()

    def _configurar_estilo_tabla(self, escala):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(
            "Cortes.Treeview",
            background=theme.COLOR_CAMPO,
            fieldbackground=theme.COLOR_CAMPO,
            foreground=theme.COLOR_TEXTO,
            rowheight=int(32 * escala),
            borderwidth=0,
            font=(theme.FUENTE, int(11 * escala)),
        )
        style.configure(
            "Cortes.Treeview.Heading",
            background=theme.COLOR_BOTON,
            foreground=theme.COLOR_TEXTO_BOTON,
            relief="flat",
            padding=int(6 * escala),
            font=(theme.FUENTE, int(11 * escala), "bold"),
        )
        style.map(
            "Cortes.Treeview",
            background=[("selected", theme.COLOR_BOTON)],
            foreground=[("selected", theme.COLOR_TEXTO_BOTON)],
        )
        style.map(
            "Cortes.Treeview.Heading",
            background=[("active", theme.COLOR_BOTON_HOVER)],
        )

    def _construir_ui(self):
        fuente_titulo = ctk.CTkFont(family=theme.FUENTE, size=22, weight="bold")
        fuente_label = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")

        ctk.CTkLabel(
            self,
            text="Cortes Quincenales Registrados",
            font=fuente_titulo,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", padx=25, pady=(20, 14))

        tabla_frame = ctk.CTkFrame(
            self,
            fg_color=theme.COLOR_CAMPO,
            border_color=theme.COLOR_BORDE_SUAVE,
            border_width=1,
            corner_radius=10,
        )
        tabla_frame.pack(fill="both", expand=True, padx=25, pady=(0, 16))
        escala = tabla_frame._get_widget_scaling()
        self._configurar_estilo_tabla(escala)

        columnas = ("id_corte", "id_emp", "fecha_corte", "inicio", "fin", "monto")
        self.tree = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings",
            height=6,
            style="Cortes.Treeview",
        )

        encabezados = {
            "id_corte": ("ID Corte", 80),
            "id_emp": ("ID Empleado", 100),
            "fecha_corte": ("Fecha Corte", 115),
            "inicio": ("Fecha Inicio", 115),
            "fin": ("Fecha Fin", 115),
            "monto": ("Monto", 115),
        }

        for col, (texto, ancho) in encabezados.items():
            self.tree.heading(col, text=texto)
            self.tree.column(col, anchor="center", width=int(ancho * escala))

        scrollbar = ctk.CTkScrollbar(
            tabla_frame, orientation="vertical", command=self.tree.yview,
            fg_color=theme.COLOR_CAMPO,
            button_color=theme.COLOR_BORDE_SUAVE,
            button_hover_color=theme.COLOR_BOTON_HOVER,
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(6, 0), pady=6)
        scrollbar.pack(side="right", fill="y", padx=(2, 6), pady=6)

        acciones = ctk.CTkFrame(self, fg_color="transparent")
        acciones.pack(fill="x", padx=25, pady=(0, 20))

        ctk.CTkButton(
            acciones,
            text="Cerrar",
            width=105,
            height=38,
            corner_radius=8,
            font=fuente_label,
            fg_color="transparent",
            border_width=1,
            border_color=theme.COLOR_BORDE_SUAVE,
            text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            command=self._cerrar,
        ).pack(side="right")

        ctk.CTkButton(
            acciones,
            text="Actualizar lista",
            width=140,
            height=38,
            corner_radius=8,
            font=fuente_label,
            fg_color=theme.COLOR_BOTON,
            hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self._cargar_cortes,
        ).pack(side="right", padx=(0, 10))

    def _cargar_cortes(self):
        for fila in self.tree.get_children():
            self.tree.delete(fila)

        cortes = CorteQuincenalController.listar_cortes()
        if cortes:
            for registro in cortes:
                self.tree.insert("", "end", values=registro)
        else:
            self.tree.insert(
                "", "end", values=("Sin registros", "", "", "", "", "")
            )