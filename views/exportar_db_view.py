from datetime import datetime
from tkinter import filedialog
import customtkinter as ctk
from styles import theme
from views.dialogo import avisar
from views.ventana import estilizar_ventana
from controllers.export_controller import ExportController


class ExportarDBView(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent, fg_color=theme.COLOR_TARJETA)
        self.title("Exportar Base de Datos - VEPO")
        estilizar_ventana(self)
        self.geometry("480x270")
        self.resizable(False, False)
        self.transient(parent.winfo_toplevel())

        self.formato_var = ctk.StringVar(value="Plain SQL (.sql)")
        self.ruta_var = ctk.StringVar(value="")

        self._construir_ui()

        self.update_idletasks()
        x = parent.winfo_rootx() + (parent.winfo_width() - self.winfo_reqwidth()) // 2
        y = parent.winfo_rooty() + (parent.winfo_height() - self.winfo_reqheight()) // 2
        self.geometry(f"+{x}+{y}")

        self.after(150, self._tomar_foco)

    def _tomar_foco(self):
        if self.winfo_exists():
            self.grab_set()

    def _construir_ui(self):
        fuente_titulo = ctk.CTkFont(family=theme.FUENTE, size=22, weight="bold")
        fuente_label = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")
        fuente_texto = ctk.CTkFont(family=theme.FUENTE, size=14)

        ctk.CTkLabel(
            self,
            text="Exportar Respaldo de Base de Datos",
            font=fuente_titulo,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", padx=25, pady=(22, 16))

        frame_formato = ctk.CTkFrame(self, fg_color="transparent")
        frame_formato.pack(fill="x", padx=25, pady=5)

        ctk.CTkLabel(
            frame_formato,
            text="Formato:",
            font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(side="left", padx=(0, 12))

        self.combo_formato = ctk.CTkComboBox(
            frame_formato,
            values=["Plain SQL (.sql)", "Excel (.xlsx)"],
            variable=self.formato_var,
            width=220,
            height=36,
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
        self.combo_formato.pack(side="left")

        frame_ruta = ctk.CTkFrame(self, fg_color="transparent")
        frame_ruta.pack(fill="x", padx=25, pady=(16, 5))

        ctk.CTkEntry(
            frame_ruta,
            textvariable=self.ruta_var,
            font=fuente_texto,
            text_color=theme.COLOR_TEXTO,
            height=38,
            corner_radius=8,
            fg_color=theme.COLOR_CAMPO,
            border_color=theme.COLOR_BORDE_SUAVE,
        ).pack(side="left", fill="x", expand=True, padx=(0, 10))

        ctk.CTkButton(
            frame_ruta,
            text="Elegir ruta...",
            width=115,
            height=38,
            corner_radius=8,
            font=fuente_label,
            fg_color="transparent",
            border_width=1,
            border_color=theme.COLOR_BORDE_SUAVE,
            text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            command=self._seleccionar_archivo,
        ).pack(side="right")

        frame_botones = ctk.CTkFrame(self, fg_color="transparent")
        frame_botones.pack(fill="x", padx=25, pady=(24, 20))

        ctk.CTkButton(
            frame_botones,
            text="Cancelar",
            width=110,
            height=38,
            corner_radius=8,
            font=fuente_label,
            fg_color="transparent",
            border_width=1,
            border_color=theme.COLOR_BORDE_SUAVE,
            text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            command=self.destroy,
        ).pack(side="right")

        ctk.CTkButton(
            frame_botones,
            text="Exportar",
            width=120,
            height=38,
            corner_radius=8,
            font=fuente_label,
            fg_color=theme.COLOR_BOTON,
            hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self._ejecutar_exportacion,
        ).pack(side="right", padx=(0, 10))

    def _seleccionar_archivo(self):
        fecha_hoy = datetime.now().strftime("%Y-%m-%d")
        es_plain = self.formato_var.get().startswith("Plain")

        if es_plain:
            nombre_sugerido = f"Respaldo_{fecha_hoy}.sql"
            extension = ".sql"
            tipos = [("Archivos SQL (*.sql)", "*.sql"), ("Todos los archivos", "*.*")]
        else:
            nombre_sugerido = f"Respaldo_{fecha_hoy}.xlsx"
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
            avisar(self, "Exportación completada", mensaje)
            self.destroy()
        else:
            avisar(self, "Error al exportar", mensaje, tipo="error")
            self.grab_set()