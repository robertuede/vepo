from datetime import datetime
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from controllers.export_controller import ExportController


class ExportarDBView(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Exportar Base de Datos - VEPO")
        self.geometry("460x250")
        self.resizable(False, False)
        self.configure(bg="#2b2b2b")
        self.transient(parent.winfo_toplevel())
        self.grab_set()

        self.formato_var = tk.StringVar(value="Plain SQL (.sql)")
        self.ruta_var = tk.StringVar(value="")

        self._construir_ui()

    def _construir_ui(self):
        tk.Label(
            self,
            text="Exportar Respaldo de Base de Datos",
            font=("Helvetica", 13, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(anchor="w", padx=20, pady=(18, 12))

        frame_formato = tk.Frame(self, bg="#2b2b2b")
        frame_formato.pack(fill="x", padx=20, pady=5)

        tk.Label(
            frame_formato,
            text="Formato:",
            font=("Helvetica", 10, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(side="left", padx=(0, 12))

        combo_formato = ttk.Combobox(
            frame_formato,
            values=["Plain SQL (.sql)", "Excel (.xlsx)"],
            textvariable=self.formato_var,
            state="readonly",
            width=22,
        )
        combo_formato.pack(side="left")

        frame_ruta = tk.Frame(self, bg="#2b2b2b")
        frame_ruta.pack(fill="x", padx=20, pady=(14, 5))

        tk.Entry(
            frame_ruta,
            textvariable=self.ruta_var,
            font=("Helvetica", 10),
            bg="#3b3b3b",
            fg="white",
            insertbackground="white",
            relief="solid",
            bd=1,
        ).pack(side="left", fill="x", expand=True, ipady=4, padx=(0, 8))

        tk.Button(
            frame_ruta,
            text="Elegir ruta...",
            font=("Helvetica", 10, "bold"),
            bg="#3b3b3b",
            fg="white",
            cursor="hand2",
            padx=10,
            pady=3,
            command=self._seleccionar_archivo,
        ).pack(side="right")

        frame_botones = tk.Frame(self, bg="#2b2b2b")
        frame_botones.pack(fill="x", padx=20, pady=(24, 15))

        tk.Button(
            frame_botones,
            text="Cancelar",
            font=("Helvetica", 10),
            bg="#3b3b3b",
            fg="white",
            cursor="hand2",
            padx=14,
            pady=5,
            command=self.destroy,
        ).pack(side="right")

        tk.Button(
            frame_botones,
            text="Exportar",
            font=("Helvetica", 10, "bold"),
            bg="#245f8a",
            fg="white",
            cursor="hand2",
            padx=16,
            pady=5,
            command=self._ejecutar_exportacion,
        ).pack(side="right", padx=(0, 10))

    def _seleccionar_archivo(self):
        fecha_hoy = datetime.now().strftime("%Y-%m-%d")
        es_plain = self.formato_var.get().startswith("Plain")

        if es_plain:
            nombre_sugerido = f"Respaldo{fecha_hoy}.sql"
            extension = ".sql"
            tipos = [("Archivos SQL (*.sql)", "*.sql"), ("Todos los archivos", "*.*")]
        else:
            nombre_sugerido = f"Respaldo{fecha_hoy}.xlsx"
            extension = ".xlsx"
            tipos = [("Archivos Excel (*.xlsx)", "*.xlsx"), ("Todos los archivos", "*.*")]

        ruta = filedialog.asksaveasfilename(
            parent=self,
            title="Guardar respaldo como",
            initialfile=nombre_sugerido,
            defaultextension=extension,
            filetypes=tipos,
        )
        if ruta:
            self.ruta_var.set(ruta)

    def _ejecutar_exportacion(self):
        ruta = self.ruta_var.get().strip()
        if not ruta:
            self._seleccionar_archivo()
            ruta = self.ruta_var.get().strip()
            if not ruta:
                return

        if self.formato_var.get().startswith("Plain"):
            ok, mensaje = ExportController.exportar_plain_sql(ruta)
        else:
            ok, mensaje = ExportController.exportar_excel(ruta)

        if ok:
            messagebox.showinfo("Exportación completada", mensaje, parent=self)
            self.destroy()
        else:
            messagebox.showerror("Error al exportar", mensaje, parent=self)