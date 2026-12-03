import tkinter as tk
from controllers.egreso_controller import EgresoController
import customtkinter as ctk
from styles import theme
from views.dialogo import confirmar, avisar
from views.selector_fecha import SelectorFecha

class EgresosView(ctk.CTkFrame):
    def __init__(
        self,
        parent,
        nombre_usuario,
        id_employee,
        on_cerrar_sidebar=None,
    ):
        super().__init__(parent, fg_color=theme.COLOR_FONDO, corner_radius=0)
        self.nombre_usuario = nombre_usuario
        self.id_employee = id_employee
        self.on_cerrar_sidebar = on_cerrar_sidebar

        self.historial_visible = False
        self.id_egreso_editando = None
        self.id_egreso_seleccionado = None
        self.egresos = {}
        self._filas_ui = {}
        self._labels_razon = []

        self._construir_ui()

    def _construir_ui(self):
        
        if self.on_cerrar_sidebar:
            self.bind("<Button-1>", lambda e: self.on_cerrar_sidebar())

        fuente_titulo = ctk.CTkFont(family=theme.FUENTE, size=24, weight="bold")
        fuente_label = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")
        fuente_texto = ctk.CTkFont(family=theme.FUENTE, size=14,)

        ctk.CTkLabel(
            self,
            text="Registrar Egreso",
            font=fuente_titulo,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = ctk.CTkFrame(self, fg_color="transparent")
        form_frame.pack(anchor="w", padx=20, pady=5)

        # 1. FECHA
        frame_fecha = ctk.CTkFrame(form_frame, fg_color="transparent")
        frame_fecha.pack(side="left", padx=(0, 20), anchor="n")

        ctk.CTkLabel(
            frame_fecha,
            text="Fecha (dd/mm/aaaa)",
            font=fuente_label,
            text_color=theme.COLOR_TEXTO
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_fecha = SelectorFecha(frame_fecha)
        self.entrada_fecha.pack(anchor="w")

        # 2. RAZÓN DEL EGRESO
        frame_razon=ctk.CTkFrame(form_frame, fg_color="transparent"
        )
        frame_razon.pack(side="left", padx=(0, 25), anchor="n")

        ctk.CTkLabel(
            frame_razon,
            text="Razón",
            font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_razon = ctk.CTkEntry(
            frame_razon,
            font=fuente_texto,
            text_color=theme.COLOR_TEXTO,
            corner_radius=8,
            border_color=theme.COLOR_BORDE_SUAVE,
            fg_color=theme.COLOR_CAMPO,
            width=160,
            height=40

        )
        self.entrada_razon.pack()

        # 3. CANTIDAD
        frame_cantidad = ctk.CTkFrame(form_frame, fg_color="transparent")
        frame_cantidad.pack(side="left", padx=(0, 20), anchor="n")

        ctk.CTkLabel(
            frame_cantidad,
            text="Cantidad",
            font=fuente_label,
            text_color=theme.COLOR_TEXTO
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_cantidad = ctk.CTkEntry(
            frame_cantidad,
            font=fuente_texto,
            width=160,
            height=40,
            corner_radius=8,
            text_color=theme.COLOR_TEXTO,
            fg_color=theme.COLOR_CAMPO,
            border_color=theme.COLOR_BORDE_SUAVE
        )
        self.entrada_cantidad.pack()

        # 4. BOTÓN REGISTRAR
        frame_boton = ctk.CTkFrame(form_frame, fg_color="transparent")
        frame_boton.pack(side="left", anchor="s", pady=(22, 0))

        self.btn_registrar_egreso = ctk.CTkButton(
            frame_boton,
            text="Registrar",
            width=130,
            height=40,
            font=fuente_label,
            corner_radius=10,
            fg_color=theme.COLOR_BOTON,
            hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.accion_registrar_egreso,
            )
        self.btn_registrar_egreso.pack()

        fila_historial = ctk.CTkFrame(self, fg_color="transparent")
        fila_historial.pack(anchor="w", padx=30, pady=(25, 10))
        
        self.btn_historial = ctk.CTkButton(
            fila_historial,
            text="Ver historial ▼",
            text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            font=fuente_label,
            width=170,
            height=40,
            corner_radius=10,
            border_width=2,
            border_color=theme.COLOR_BORDE_SUAVE,
            fg_color="transparent",
            command=self.alternar_historial_egresos,
        )
        self.btn_historial.pack(side="left")

        self.frame_historial = ctk.CTkFrame(self, fg_color="transparent")

       

        frame_botones = ctk.CTkFrame(self.frame_historial, fg_color="transparent")
        frame_botones.pack(anchor="w", padx=30, pady=(0, 15))

        self.inner_historial = ctk.CTkScrollableFrame(
        self.frame_historial, corner_radius=10, height=320,
        fg_color=theme.COLOR_CAMPO,
        border_width=1, border_color=theme.COLOR_BORDE_SUAVE,
        scrollbar_button_color=theme.COLOR_BORDE_SUAVE,
        scrollbar_button_hover_color=theme.COLOR_BOTON_HOVER,
        )
        self.inner_historial.pack(fill="both", expand=True, padx=30, pady=(0, 10))
 
        ctk.CTkButton(
            frame_botones,
            text="Editar seleccionado",
            height=38,
            corner_radius=10,
            font=fuente_label,
            fg_color=theme.COLOR_BOTON,
            hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.iniciar_edicion_egreso,
        ).pack(side="left", padx=(0, 10))
        ctk.CTkButton(
            frame_botones,
            height=38,
            corner_radius=10,
            text="Eliminar seleccionado",
            text_color=theme.COLOR_TEXTO_BOTON,
            font= fuente_label,
            fg_color=theme.COLOR_PELIGRO,
            hover_color=theme.COLOR_BOTON_HOVER,
            command=self.eliminar_egreso,
        ).pack(side="left", padx=(0, 10))
        ctk.CTkButton(
            frame_botones,
            text="Cancelar edición",
            height=38,
            corner_radius=10,
            font=fuente_texto,
            fg_color="transparent",
            text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            border_width=2,
            border_color=theme.COLOR_BORDE_SUAVE,
            command=self.salir_edicion_egreso,
        ).pack(side="left")

        self.refresh_table_egresos()

    def alternar_historial_egresos(self):
        if self.historial_visible:
            self.frame_historial.pack_forget()
            self.btn_historial.configure(text="Ver historial ▼")
            self.historial_visible = False
        else:
            self.frame_historial.pack(fill="both", expand=True)
            self.btn_historial.configure(text="Ocultar historial ▲")
            self.historial_visible = True

    def _seleccionar_fila(self, iid):
            self.id_egreso_seleccionado = iid
            for key, fila in self._filas_ui.items():
                if fila.winfo_exists():
                    fila.configure(
                    fg_color=(
                    theme.COLOR_BORDE_SUAVE if key == iid
                        else theme.COLOR_FONDO
                     )
                )

    def alternar_historial_egresos(self):
        if self.historial_visible:
            self.frame_historial.pack_forget()
            self.btn_historial.configure(text="Ver historial ▼")
            self.historial_visible = False
        else:
            self.frame_historial.pack(fill="both", expand=True)
            self.btn_historial.configure(text="Ocultar historial ▲")
            self.historial_visible = True
            self.update_idletasks()
            self._ajustar_ancho_filas(
                type("Evt", (), {"width": self.canvas_historial.winfo_width()})()
            )
    def refresh_table_egresos(self):
        for hijo in self.inner_historial.winfo_children():
            hijo.destroy()
        self.egresos = {}
        self._filas_ui = {}
        self._labels_razon = []
        self.id_egreso_seleccionado = None

        fuente_fila = ctk.CTkFont(family=theme.FUENTE, size=14)
        fuente_fila_b = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")

        egresos = EgresoController.listar_egresos()

        if not egresos:
            ctk.CTkLabel(
                self.inner_historial, text="No hay registros",
                font=fuente_fila, text_color=theme.COLOR_TEXTO_SUAVE,
            ).pack(fill="x", pady=14)
            return

        wrap_razon = 500

        for id_egreso, id_employee, fecha, reason, cantidad in egresos:
            iid = str(id_egreso)
            self.egresos[iid] = (id_egreso, id_employee, fecha, reason, cantidad)

            fila = ctk.CTkFrame(
                self.inner_historial, corner_radius=8,
                fg_color=theme.COLOR_FONDO,
            )
            fila.pack(fill="x", padx=4, pady=3)
            self._filas_ui[iid] = fila

            lbl_emp = ctk.CTkLabel(
                fila, text=f"Emp: {id_employee}", width=90,
                font=fuente_fila_b, text_color=theme.COLOR_TEXTO,
            )
            lbl_emp.pack(side="left", anchor="n", padx=(10, 0), pady=8)

            lbl_fecha = ctk.CTkLabel(
                fila, text=str(fecha), width=100,
                font=fuente_fila, text_color=theme.COLOR_TEXTO,
            )
            lbl_fecha.pack(side="left", anchor="n", pady=8)

            lbl_cant = ctk.CTkLabel(
                fila, text=str(cantidad), width=100, anchor="e",
                font=fuente_fila_b, text_color=theme.COLOR_TEXTO,
            )
            lbl_cant.pack(side="right", anchor="n", padx=(0, 10), pady=8)

            lbl_razon = ctk.CTkLabel(
                fila, text=str(reason or ""), anchor="w", justify="left",
                wraplength=wrap_razon,
                font=fuente_fila, text_color=theme.COLOR_TEXTO,
            )
            lbl_razon.pack(side="left", fill="x", expand=True, padx=8, pady=8)
            self._labels_razon.append(lbl_razon)

            for w in (fila, lbl_emp, lbl_fecha, lbl_razon, lbl_cant):
                w.bind("<Button-1>", lambda _e, k=iid: self._seleccionar_fila(k))

    def accion_registrar_egreso(self):
        fecha = self.entrada_fecha.get().strip()
        reason = self.entrada_razon.get().strip()
        cantidad = self.entrada_cantidad.get().strip()

        if self.id_egreso_editando is None:
            exito, mensaje = EgresoController.registrar(
                self.nombre_usuario, fecha, reason, cantidad
            )
            titulo_error = "Error al registrar"
        else:
            exito, mensaje = EgresoController.actualizar(
                self.id_egreso_editando, fecha, reason, cantidad
            )
            titulo_error = "Error al actualizar"

        if exito:
            self.salir_edicion_egreso()
            self.refresh_table_egresos()
        else:
            avisar(self,titulo_error, mensaje,tipo="error")

    def iniciar_edicion_egreso(self):
        iid = self.id_egreso_seleccionado
        if not iid or iid not in self.egresos:
            avisar(self,"Aviso", "Selecciona un registro para editar.")
            return

        id_egreso, _id_emp, fecha, reason, cantidad = self.egresos[iid]
        ok, fecha_obj, error_msg = EgresoController.parsear_fecha_edicion(fecha)
        if not ok:
            avisar(self,"Error de fecha", error_msg,tipo="error")
            return

        self.id_egreso_editando = id_egreso
        self.entrada_fecha.set_date(fecha_obj)
        self.entrada_razon.delete(0, tk.END)
        self.entrada_razon.insert(0, str(reason or ""))
        self.entrada_cantidad.delete(0, tk.END)
        self.entrada_cantidad.insert(0, str(cantidad))
        self.btn_registrar_egreso.configure(text="Actualizar")

    def eliminar_egreso(self):
        iid = self.id_egreso_seleccionado
        if not iid or iid not in self.egresos:
            avisar(self,"Aviso", "Selecciona un registro para eliminar.")
            return

        if confirmar(self,"Confirmar", "¿Deseas eliminar el registro seleccionado?",
                     texto_si="Eliminar",
                     texto_no="Cancelar",
                     peligro=True,):
            exito, mensaje = EgresoController.eliminar(int(iid))
            if exito:
                if self.id_egreso_editando == int(iid):
                    self.salir_edicion_egreso()
                self.refresh_table_egresos()
            else:
                avisar(self,"Error BD", mensaje,tipo="error")

    def salir_edicion_egreso(self):
        self.id_egreso_editando = None
        self.entrada_razon.delete(0, tk.END)
        self.entrada_cantidad.delete(0, tk.END)
        self.btn_registrar_egreso.configure(text="Registrar")