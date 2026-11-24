from datetime import date
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from controllers.ingreso_controller import IngresoController
from controllers.corte_quincenal_pdf_controller import CorteQuincenalPDFController
from views.cortes_registrados_view import CortesRegistradosView
from controllers.corte_quincenal_controller import CorteQuincenalController

class CorteQuincenalView(tk.Toplevel):
    def __init__(self, parent, id_employee=None, nombre_usuario=None):
        super().__init__(parent)
        self.title("Corte Quincenal de Ingresos - VEPO")
        self.geometry("450x325")
        self.configure(bg="#2b2b2b")
        self.transient(parent.winfo_toplevel())
        self.grab_set()
        self.id_employee = id_employee
        self.nombre_usuario = nombre_usuario

        self.ultimo_corte = None
        self.ultimo_mes = None
        self.ultimo_anio = None
        self.ultima_quincena = None

        self._construir_ui()
        self._calcular_corte()
    def _construir_ui(self):
        hoy = date.today()
        quincena_default = (
            "1.ª Quincena (1-15)" if hoy.day <= 15 else "2.ª Quincena (16-fin)"
        )

        tk.Label(
            self,
            text="Corte Quincenal de Ingresos",
            font=("Helvetica", 13, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(anchor="w", padx=20, pady=(15, 10))

        filtros = tk.Frame(self, bg="#2b2b2b")
        filtros.pack(anchor="w", padx=20, pady=5)

        tk.Label(
            filtros,
            text="Mes:",
            fg="white",
            bg="#2b2b2b",
            font=("Helvetica", 10, "bold"),
        ).grid(row=0, column=0, padx=(0, 6))

        self.mes_var = tk.IntVar(value=hoy.month)
        tk.Spinbox(
            filtros,
            from_=1,
            to=12,
            width=4,
            textvariable=self.mes_var,
            font=("Helvetica", 10),
        ).grid(row=0, column=1, padx=(0, 12))

        tk.Label(
            filtros,
            text="Año:",
            fg="white",
            bg="#2b2b2b",
            font=("Helvetica", 10, "bold"),
        ).grid(row=0, column=2, padx=(0, 6))

        self.anio_var = tk.IntVar(value=hoy.year)
        tk.Spinbox(
            filtros,
            from_=2020,
            to=2100,
            width=6,
            textvariable=self.anio_var,
            font=("Helvetica", 10),
        ).grid(row=0, column=3, padx=(0, 12))

        self.quincena_var = tk.StringVar(value=quincena_default)
        ttk.Combobox(
            filtros,
            values=["1.ª Quincena (1-15)", "2.ª Quincena (16-fin)"],
            textvariable=self.quincena_var,
            state="readonly",
            width=20,
        ).grid(row=0, column=4)
        # Dentro de _construir_ui(), debajo de `filtros`:
        fila_fecha = tk.Frame(self, bg="#2b2b2b")
        fila_fecha.pack(anchor="w", padx=20, pady=(6, 2))

        tk.Label(
            fila_fecha,
            text="Fecha registro (dd/mm/aaaa):",
            fg="white",
            bg="#2b2b2b",
            font=("Helvetica", 10, "bold"),
        ).pack(side="left", padx=(0, 8))

        self.fecha_registro_var = tk.StringVar(value=hoy.strftime("%d/%m/%Y"))
        tk.Entry(
            fila_fecha,
            textvariable=self.fecha_registro_var,
            width=14,
            font=("Helvetica", 10),
            bg="#3b3b3b",
            fg="white",
            insertbackground="white",
        ).pack(side="left")

        self.resumen_var = tk.StringVar(
            value="Selecciona un periodo y haz clic en Calcular."
        )
        tk.Label(
            self,
            textvariable=self.resumen_var,
            justify="left",
            anchor="nw",
            font=("Helvetica", 10),
            fg="white",
            bg="#3b3b3b",
            padx=14,
            pady=12,
        ).pack(fill="both", expand=True, padx=20, pady=12)

        acciones = tk.Frame(self, bg="#2b2b2b")
        acciones.pack(anchor="e", padx=20, pady=(0, 15))

        tk.Button(
            acciones,
            text="Exportar PDF",
            font=("Helvetica", 10, "bold"),
            bg="#2e7d32",
            fg="white",
            cursor="hand2",
            padx=14,
            pady=4,
            command=self._exportar_pdf,
        ).pack(side="left", padx=(0, 10))

        tk.Button(
            acciones,
            text="Calcular corte",
            font=("Helvetica", 10, "bold"),
            bg="#245f8a",
            fg="white",
            cursor="hand2",
            padx=14,
            pady=4,
            command=self._calcular_corte,
        ).pack(side="left")
    # En el frame `acciones` de _construir_ui():
        tk.Button(
            acciones,
            text="Ver cortes guardados",
            font=("Helvetica", 10, "bold"),
            bg="#3b3b3b",
            fg="white",
            cursor="hand2",
            padx=12,
            pady=4,
            command=self._ver_cortes_guardados,
        ).pack(side="left", padx=(0, 10))

        tk.Button(
            acciones,
            text="Guardar corte",
            font=("Helvetica", 10, "bold"),
            bg="#1f5f8b",
            fg="white",
            cursor="hand2",
            padx=12,
            pady=4,
            command=self._guardar_corte,
        ).pack(side="left", padx=(0, 10))
    def _calcular_corte(self):
        try:
            mes_val = int(self.mes_var.get())
            anio_val = int(self.anio_var.get())
            if not (1 <= mes_val <= 12):
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Aviso", "Ingresa un mes (1-12) y año válidos.", parent=self
            )
            return

        num_q = 1 if self.quincena_var.get().startswith("1") else 2
        datos = IngresoController.calcular_corte_quincenal(anio_val, mes_val, num_q)
        pt = datos["por_tipo"]

        self.ultimo_corte = datos
        self.ultimo_mes = mes_val
        self.ultimo_anio = anio_val
        self.ultima_quincena = num_q

        self.resumen_var.set(
            f"{datos['etiqueta']}\n"
            f"Registros: {datos['cantidad_registros']}\n"
            f"-----------------------------\n"
            f"Ventana:    ${pt.get('Ventana', 0.0):,.2f}\n"
            f"Ruta:       ${pt.get('Ruta', 0.0):,.2f}\n"
            f"Garrafones: ${pt.get('Garrafones', 0.0):,.2f}\n"
            f"-----------------------------\n"
            f"TOTAL CORTE: ${datos['total']:,.2f}"
        )

    def _exportar_pdf(self):
        if self.ultimo_corte is None:
            self._calcular_corte()
            if self.ultimo_corte is None:
                return

        nombre_sugerido = (
            f"CORTE{self.ultimo_anio}/{self.ultimo_mes:02d}_Q{self.ultima_quincena}.pdf"
        )
        ruta = filedialog.asksaveasfilename(
            parent=self,
            title="Guardar corte quincenal en PDF",
            initialfile=nombre_sugerido,
            defaultextension=".pdf",
            filetypes=[("Archivos PDF (*.pdf)", "*.pdf"), ("Todos los archivos", "*.*")],
        )
        if not ruta:
            return

        ok, mensaje = CorteQuincenalPDFController.exportar_corte_pdf(
            ruta, self.ultimo_corte
        )
        if ok:
            messagebox.showinfo("PDF generado", mensaje, parent=self)
        else:
            messagebox.showerror("Error al exportar PDF", mensaje, parent=self)
    # Métodos en CorteQuincenalView:
    def _guardar_corte(self):
        if self.ultimo_corte is None:
            self._calcular_corte()
            if self.ultimo_corte is None:
                return

        ok, mensaje = CorteQuincenalController.guardar_corte(
            self.ultimo_corte,
            id_employee=self.id_employee,
            nombre_usuario=self.nombre_usuario,
            fecha_registro=self.fecha_registro_var.get(),
        )
        if ok:
            messagebox.showinfo("Corte guardado", mensaje, parent=self)
        else:
            messagebox.showerror("Error al guardar", mensaje, parent=self)
    def _ver_cortes_guardados(self):
        CortesRegistradosView(self)