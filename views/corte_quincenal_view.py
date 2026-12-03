from datetime import date
from tkinter import filedialog
import customtkinter as ctk
from styles import theme
from views.dialogo import avisar
from views.selector_fecha import SelectorFecha
from views.ventana import estilizar_ventana
from views.cortes_registrados_view import CortesRegistradosView
from controllers.ingreso_controller import IngresoController
from controllers.corte_quincenal_pdf_controller import CorteQuincenalPDFController
from controllers.corte_quincenal_controller import CorteQuincenalController


class CorteQuincenalView(ctk.CTkToplevel):
    def __init__(self, parent, id_employee=None, nombre_usuario=None):
        super().__init__(parent, fg_color=theme.COLOR_TARJETA)
        self.title("Corte Quincenal de Ingresos - VEPO")
        estilizar_ventana(self)
        self.geometry("600x430")
        self.resizable(False, False)
        self.transient(parent.winfo_toplevel())

        self.id_employee = id_employee
        self.nombre_usuario = nombre_usuario

        self.ultimo_corte = None
        self.ultimo_mes = None
        self.ultimo_anio = None
        self.ultima_quincena = None

        self._construir_ui()
        self._calcular_corte()

        self.update_idletasks()
        top = parent.winfo_toplevel()
        x = top.winfo_rootx() + (top.winfo_width() - self.winfo_reqwidth()) // 2
        y = top.winfo_rooty() + (top.winfo_height() - self.winfo_reqheight()) // 2
        self.geometry(f"+{x}+{y}")

        self.after(150, self._tomar_foco)

    def _tomar_foco(self):
        if self.winfo_exists():
            self.grab_set()

    def _construir_ui(self):
        hoy = date.today()
        quincena_default = (
            "1.ª Quincena (1-15)" if hoy.day <= 15 else "2.ª Quincena (16-fin)"
        )

        fuente_titulo = ctk.CTkFont(family=theme.FUENTE, size=22, weight="bold")
        fuente_label = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")
        fuente_texto = ctk.CTkFont(family=theme.FUENTE, size=14)

        ctk.CTkLabel(
            self,
            text="Corte Quincenal de Ingresos",
            font=fuente_titulo,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", padx=25, pady=(20, 14))

        # --- Filtros de periodo ---
        filtros = ctk.CTkFrame(self, fg_color="transparent")
        filtros.pack(fill="x", padx=25, pady=4)

        ctk.CTkLabel(
            filtros,
            text="Mes:",
            font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(side="left", padx=(0, 8))

        self.mes_var = ctk.StringVar(value=str(hoy.month))
        self.combo_mes = ctk.CTkComboBox(
            filtros,
            values=[str(m) for m in range(1, 13)],
            variable=self.mes_var,
            width=75,
            height=34,
            corner_radius=8,
            state="readonly",
            font=fuente_texto,
            dropdown_font=fuente_texto,
            fg_color=theme.COLOR_CAMPO,
            text_color=theme.COLOR_TEXTO,
            border_color=theme.COLOR_BORDE_SUAVE,
            border_width=2,
            button_color=theme.COLOR_BORDE_SUAVE,
            button_hover_color=theme.COLOR_BOTON_HOVER,
            dropdown_fg_color=theme.COLOR_CAMPO,
            dropdown_text_color=theme.COLOR_TEXTO,
            dropdown_hover_color=theme.COLOR_HOVER_SUAVE,
        )
        self.combo_mes.pack(side="left", padx=(0, 14))

        ctk.CTkLabel(
            filtros,
            text="Año:",
            font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(side="left", padx=(0, 8))

        self.anio_var = ctk.StringVar(value=str(hoy.year))
        ctk.CTkEntry(
            filtros,
            textvariable=self.anio_var,
            width=80,
            height=34,
            corner_radius=8,
            font=fuente_texto,
            fg_color=theme.COLOR_CAMPO,
            text_color=theme.COLOR_TEXTO,
            border_color=theme.COLOR_BORDE_SUAVE,
        ).pack(side="left", padx=(0, 14))

        self.quincena_var = ctk.StringVar(value=quincena_default)
        self.combo_quincena = ctk.CTkComboBox(
            filtros,
            values=["1.ª Quincena (1-15)", "2.ª Quincena (16-fin)"],
            variable=self.quincena_var,
            width=210,
            height=34,
            corner_radius=8,
            state="readonly",
            font=fuente_texto,
            dropdown_font=fuente_texto,
            fg_color=theme.COLOR_CAMPO,
            text_color=theme.COLOR_TEXTO,
            border_color=theme.COLOR_BORDE_SUAVE,
            border_width=2,
            button_color=theme.COLOR_BORDE_SUAVE,
            button_hover_color=theme.COLOR_BOTON_HOVER,
            dropdown_fg_color=theme.COLOR_CAMPO,
            dropdown_text_color=theme.COLOR_TEXTO,
            dropdown_hover_color=theme.COLOR_HOVER_SUAVE,
        )
        self.combo_quincena.pack(side="left", fill="x", expand=True)

        # --- Fecha de registro con SelectorFecha ---
        fila_fecha = ctk.CTkFrame(self, fg_color="transparent")
        fila_fecha.pack(fill="x", padx=25, pady=(12, 4))

        ctk.CTkLabel(
            fila_fecha,
            text="Fecha registro:",
            font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(side="left", padx=(0, 10))

        self.selector_fecha = SelectorFecha(fila_fecha, alto=34)
        self.selector_fecha.pack(side="left")

        # --- Tarjeta de resumen ---
        tarjeta_resumen = ctk.CTkFrame(
            self,
            fg_color=theme.COLOR_CAMPO,
            border_color=theme.COLOR_BORDE_SUAVE,
            border_width=1,
            corner_radius=10,
        )
        tarjeta_resumen.pack(fill="both", expand=True, padx=25, pady=(14, 16))

        self.resumen_var = ctk.StringVar(
            value="Selecciona un periodo y haz clic en Calcular."
        )
        ctk.CTkLabel(
            tarjeta_resumen,
            textvariable=self.resumen_var,
            justify="left",
            anchor="nw",
            font=fuente_texto,
            text_color=theme.COLOR_TEXTO,
        ).pack(fill="both", expand=True, padx=16, pady=14)

        # --- Botones de acción ---
        acciones = ctk.CTkFrame(self, fg_color="transparent")
        acciones.pack(fill="x", padx=25, pady=(0, 20))

        ctk.CTkButton(
            acciones,
            text="Ver cortes guardados",
            width=155,
            height=38,
            corner_radius=8,
            font=fuente_label,
            fg_color="transparent",
            border_width=1,
            border_color=theme.COLOR_BORDE_SUAVE,
            text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            command=self._ver_cortes_guardados,
        ).pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            acciones,
            text="Exportar PDF",
            width=115,
            height=38,
            corner_radius=8,
            font=fuente_label,
            fg_color="transparent",
            border_width=1,
            border_color=theme.COLOR_BORDE_SUAVE,
            text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            command=self._exportar_pdf,
        ).pack(side="left")

        ctk.CTkButton(
            acciones,
            text="Guardar corte",
            width=125,
            height=38,
            corner_radius=8,
            font=fuente_label,
            fg_color=theme.COLOR_BOTON,
            hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self._guardar_corte,
        ).pack(side="right")

        ctk.CTkButton(
            acciones,
            text="Calcular corte",
            width=125,
            height=38,
            corner_radius=8,
            font=fuente_label,
            fg_color=theme.COLOR_BOTON,
            hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self._calcular_corte,
        ).pack(side="right", padx=(0, 8))

    def _calcular_corte(self):
        try:
            mes_val = int(self.mes_var.get())
            anio_val = int(self.anio_var.get())
            if not (1 <= mes_val <= 12) or not (2000 <= anio_val <= 2100):
                raise ValueError
        except ValueError:
            avisar(self, "Aviso", "Ingresa un mes (1-12) y año válidos.", tipo="error")
            self.grab_set()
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
            f"CORTE_{self.ultimo_anio}-{self.ultimo_mes:02d}_Q{self.ultima_quincena}.pdf"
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
            avisar(self, "PDF generado", mensaje)
        else:
            avisar(self, "Error al exportar PDF", mensaje, tipo="error")
        self.grab_set()

    def _guardar_corte(self):
        if self.ultimo_corte is None:
            self._calcular_corte()
            if self.ultimo_corte is None:
                return

        ok, mensaje = CorteQuincenalController.guardar_corte(
            self.ultimo_corte,
            id_employee=self.id_employee,
            nombre_usuario=self.nombre_usuario,
            fecha_registro=self.selector_fecha.get(),
        )
        if ok:
            avisar(self, "Corte guardado", mensaje)
        else:
            avisar(self, "Error al guardar", mensaje, tipo="error")
        self.grab_set()

    def _ver_cortes_guardados(self):
        CortesRegistradosView(self)