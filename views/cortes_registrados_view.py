import tkinter as tk
from tkinter import ttk
from controllers.corte_quincenal_controller import CorteQuincenalController


class CortesRegistradosView(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Quincenas Registradas - VEPO")
        self.geometry("680x360")
        self.configure(bg="#2b2b2b")
        self.transient(parent.winfo_toplevel())
        self.grab_set()

        self._construir_ui()
        self._cargar_cortes()

    def _construir_ui(self):
        tk.Label(
            self,
            text="Cortes Quincenales Registrados",
            font=("Helvetica", 13, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(anchor="w", padx=20, pady=(15, 10))

        tabla_frame = tk.Frame(self, bg="#2b2b2b")
        tabla_frame.pack(fill="both", expand=True, padx=20, pady=(0, 12))

        columnas = ("id_corte", "id_emp", "fecha_corte", "inicio", "fin", "monto")
        self.tree = ttk.Treeview(
            tabla_frame, columns=columnas, show="headings", height=10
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
            self.tree.column(col, anchor="center", width=ancho)

        scrollbar = ttk.Scrollbar(
            tabla_frame, orient="vertical", command=self.tree.yview
        )
        self.tree.configure(yscroll=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        tk.Button(
            self,
            text="Actualizar lista",
            font=("Helvetica", 10, "bold"),
            bg="#245f8a",
            fg="white",
            cursor="hand2",
            padx=14,
            pady=4,
            command=self._cargar_cortes,
        ).pack(anchor="e", padx=20, pady=(0, 15))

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