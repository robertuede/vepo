from datetime import date
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.ingreso_controller import IngresoController


class CorteQuincenalView(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Corte Quincenal de Ingresos - VEPO")
        self.geometry("430x310")
        self.configure(bg="#2b2b2b")
        self.transient(parent.winfo_toplevel())
        self.grab_set()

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

        tk.Button(
            self,
            text="Calcular corte",
            font=("Helvetica", 10, "bold"),
            bg="#245f8a",
            fg="white",
            cursor="hand2",
            padx=14,
            pady=4,
            command=self._calcular_corte,
        ).pack(anchor="e", padx=20, pady=(0, 15))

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