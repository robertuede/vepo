import tkinter as tk
from tkinter import ttk
from views.selector_fecha import SelectorFecha
from models.ingreso_model import IngresoModel
from controllers.ingreso_controller import IngresoController
from views.corte_quincenal_view import CorteQuincenalView
from views.dialogo import confirmar, avisar
import customtkinter as ctk
from styles import theme


class IngresosView(ctk.CTkFrame):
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
        self.id_sell_editando = None
        self.ventas = {}

        self._construir_ui()

    def _construir_ui(self):
        if self.on_cerrar_sidebar:
            self.bind("<Button-1>", lambda e: self.on_cerrar_sidebar())

        fuente_titulo = ctk.CTkFont(family=theme.FUENTE, size=24, weight="bold")
        fuente_label = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")
        fuente_texto = ctk.CTkFont(family=theme.FUENTE, size=14,)

        ctk.CTkLabel(
            self, text="Registrar Ingreso", font=fuente_titulo,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = ctk.CTkFrame(self, fg_color="transparent")
        form_frame.pack(anchor="w", padx=20, pady=5)

        # 1. FECHA
        frame_fecha = ctk.CTkFrame(form_frame, fg_color="transparent")
        frame_fecha.pack(side="left", padx=(0, 20), anchor="n")

        ctk.CTkLabel(
            frame_fecha, text="Fecha (dd/mm/aaaa)", font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_fecha = SelectorFecha(frame_fecha)
        self.entrada_fecha.pack(anchor="w")

        # 2. TIPO DE VENTA
        frame_tipo = ctk.CTkFrame(form_frame, fg_color="transparent")
        frame_tipo.pack(side="left", padx=(0, 25), anchor="n")

        ctk.CTkLabel(
            frame_tipo, text="Tipo de venta", font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", pady=(0, 5))

        self.tipo_venta_var = tk.StringVar(value="Ventana")
        for opc in ["Ventana", "Ruta", "Garrafones"]:
            ctk.CTkRadioButton(
                frame_tipo, text=opc, variable=self.tipo_venta_var, value=opc,
                font=fuente_texto, text_color=theme.COLOR_TEXTO,
                fg_color=theme.COLOR_BOTON, hover_color=theme.COLOR_BOTON_HOVER,
                border_color=theme.COLOR_BORDE_SUAVE,
            ).pack(anchor="w", pady=4)

        # 3. CANTIDAD
        frame_cantidad = ctk.CTkFrame(form_frame, fg_color="transparent")
        frame_cantidad.pack(side="left", padx=(0, 25), anchor="n")

        ctk.CTkLabel(
            frame_cantidad, text="Cantidad", font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_cantidad = ctk.CTkEntry(
            frame_cantidad, width=160, height=40, corner_radius=8,
            font=fuente_texto, fg_color=theme.COLOR_CAMPO,
            border_color=theme.COLOR_BORDE_SUAVE,
            text_color=theme.COLOR_TEXTO,
        )
        self.entrada_cantidad.pack()

        # 4. BOTÓN REGISTRAR
        frame_boton = ctk.CTkFrame(form_frame, fg_color="transparent")
        frame_boton.pack(side="left", anchor="n", pady=(32, 0))

        self.btn_registrar_ingreso = ctk.CTkButton(
            frame_boton, text="Registrar", width=130, height=40,
            corner_radius=10, font=fuente_label,
            fg_color=theme.COLOR_BOTON, hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.accion_registrar_ingreso,
        )
        self.btn_registrar_ingreso.pack()

        # TABLA DE HISTORIAL DE VENTAS
        
        fila_botones = ctk.CTkFrame(self, fg_color="transparent")
        fila_botones.pack(anchor="w", padx=30, pady=(25, 10))

        self.btn_historial = ctk.CTkButton(
            fila_botones, text="Ver historial ▼", width=170, height=40,
            corner_radius=10, font=fuente_label, fg_color="transparent",
            text_color=theme.COLOR_TEXTO, hover_color=theme.COLOR_HOVER_SUAVE,
            border_width=2, border_color=theme.COLOR_BORDE_SUAVE,
            command=self.alternar_historial_ingresos,
        )
        self.btn_historial.pack(side="left", padx=(0, 10))

        self.btn_corte_quincenal = ctk.CTkButton(
            fila_botones, text="Corte quincenal", width=170, height=40,
            corner_radius=10, font=fuente_label,
            fg_color=theme.COLOR_BOTON, hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.abrir_ventana_corte_quincenal,
        )
        self.btn_corte_quincenal.pack(side="left")

        self.frame_historial = ctk.CTkFrame(self, fg_color="transparent")

        tabla_frame = ctk.CTkFrame(
            self.frame_historial, corner_radius=10,
            fg_color=theme.COLOR_CAMPO,
            border_width=1, border_color=theme.COLOR_BORDE_SUAVE,
        )
        tabla_frame.pack(fill="both", expand=True, padx=30, pady=(0, 10))

        escala = self._get_widget_scaling()
        print("escala:", escala)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=theme.COLOR_CAMPO,
            foreground=theme.COLOR_TEXTO,
            fieldbackground=theme.COLOR_CAMPO,
            borderwidth=0,
            rowheight=int(34 * escala),
            font=(theme.FUENTE, int(12 * escala)),
        )
        style.configure(
            "Treeview.Heading",
            background=theme.COLOR_TARJETA,
            foreground=theme.COLOR_TEXTO,
            font=(theme.FUENTE, int(12 * escala), "bold"),
            relief="flat",
            padding=int(6 * escala),
        )
        style.map(
            "Treeview",
            background=[("selected", theme.COLOR_BOTON)],
            foreground=[("selected", theme.COLOR_TEXTO)],
        )
        style.map("Treeview.Heading", background=[("active", theme.COLOR_HOVER_SUAVE)])

        columnas = ("id_employee", "fecha", "tipo", "cantidad")
        self.tree_ingresos = ttk.Treeview(
            tabla_frame, columns=columnas, show="headings", height=8
        )

        self.tree_ingresos.heading("id_employee", text="ID Empleado")
        self.tree_ingresos.heading("fecha", text="Fecha")
        self.tree_ingresos.heading("tipo", text="Tipo de Venta")
        self.tree_ingresos.heading("cantidad", text="Cantidad")

        self.tree_ingresos.column("id_employee", anchor="center", width=int(100 * escala))
        self.tree_ingresos.column("fecha", anchor="center", width=int(150 * escala))
        self.tree_ingresos.column("tipo", anchor="center", width=int(200 * escala))
        self.tree_ingresos.column("cantidad", anchor="center", width=int(150 * escala))

        scrollbar = ctk.CTkScrollbar(
            tabla_frame, orientation="vertical",
            command=self.tree_ingresos.yview,
            fg_color=theme.COLOR_CAMPO,
            button_color=theme.COLOR_BORDE_SUAVE,
            button_hover_color=theme.COLOR_BOTON_HOVER,
        )
        self.tree_ingresos.configure(yscroll=scrollbar.set)

        self.tree_ingresos.pack(side="left", fill="both", expand=True, padx=6, pady=6)
        scrollbar.pack(side="right", fill="y", padx=(0, 4), pady=6)

        frame_botones = ctk.CTkFrame(self.frame_historial, fg_color="transparent")
        frame_botones.pack(anchor="w", padx=30, pady=(0, 15))

        ctk.CTkButton(
            frame_botones, text="Editar seleccionado", height=38,
            corner_radius=10, font=fuente_label,
            fg_color=theme.COLOR_BOTON, hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.iniciar_edicion_ingreso,
        ).pack(side="left", padx=(0, 10))
        ctk.CTkButton(
            frame_botones, text="Eliminar seleccionado", height=38,
            corner_radius=10, font=fuente_label,
            fg_color=theme.COLOR_PELIGRO, hover_color=theme.COLOR_PELIGRO,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.eliminar_ingreso,
        ).pack(side="left", padx=(0, 10))
        ctk.CTkButton(
            frame_botones, text="Cancelar edición", height=38,
            corner_radius=10, font=fuente_texto, fg_color="transparent",
            text_color=theme.COLOR_TEXTO, hover_color=theme.COLOR_HOVER_SUAVE,
            border_width=2, border_color=theme.COLOR_BORDE_SUAVE,
            command=self.salir_edicion_ingreso,
        ).pack(side="left")

        self.refresh_table_ingresos()
        
    
    def alternar_historial_ingresos(self):
        if self.historial_visible:
            self.frame_historial.pack_forget()
            self.btn_historial.configure(text="Ver historial ▼")
            self.historial_visible = False
        else:
            self.frame_historial.pack(fill="both", expand=True)
            self.btn_historial.configure(text="Ocultar historial ▲")
            self.historial_visible = True

    def refresh_table_ingresos(self):
        for row in self.tree_ingresos.get_children():
            self.tree_ingresos.delete(row)
        self.ventas = {}

        ventas = IngresoModel.get_sells()

        if ventas:
            for id_sell, id_employee, fecha, tipo, cantidad in ventas:
                self.ventas[str(id_sell)] = (id_sell, id_employee, fecha, tipo, cantidad)
                self.tree_ingresos.insert(
                    "",
                    "end",
                    iid=str(id_sell),
                    values=(id_employee, fecha, tipo, cantidad),
                )
        else:
            self.tree_ingresos.insert(
                "", "end", values=("No hay registros", "", "", "")
            )

    def accion_registrar_ingreso(self):
        fecha = self.entrada_fecha.get().strip()
        tipo = self.tipo_venta_var.get()
        cantidad = self.entrada_cantidad.get().strip()

        if self.id_sell_editando is None:
            exito, mensaje = IngresoController.registrar(
                self.nombre_usuario, fecha, tipo, cantidad
            )
            titulo_error = "Error al registrar"
        else:
            exito, mensaje = IngresoController.actualizar(
                self.id_sell_editando, fecha, tipo, cantidad
            )
            titulo_error = "Error al actualizar"

        if exito:
            self.salir_edicion_ingreso()
            self.refresh_table_ingresos()
        else:
            avisar(self,titulo_error, mensaje, tipo="error")

    def iniciar_edicion_ingreso(self):
        seleccion = self.tree_ingresos.selection()
        if not seleccion:
            avisar(self, "Aviso", "Selecciona un registro para editar.")
            return

        iid = seleccion[0]
        if iid not in self.ventas:
            return

        id_sell, _id_emp, fecha, tipo, cantidad = self.ventas[iid]
        ok, fecha_obj, error_msg = IngresoController.parsear_fecha_edicion(fecha)
        if not ok:
            avisar(self,"Error de fecha", error_msg, tipo="error")
            return

        self.id_sell_editando = id_sell
        self.entrada_fecha.set_date(fecha_obj)
        self.tipo_venta_var.set(str(tipo))
        self.entrada_cantidad.delete(0, tk.END)
        self.entrada_cantidad.insert(0, str(cantidad))
        self.btn_registrar_ingreso.configure(text="Actualizar")
    def eliminar_ingreso(self):
        seleccion = self.tree_ingresos.selection()
        if not seleccion:
            avisar(self, "Aviso", "Selecciona un registro para eliminar.")
            return

        iid = seleccion[0]
        if iid not in self.ventas:
            return

        if confirmar(self, "Eliminar registro",
            "¿Deseas eliminar el registro seleccionado?",
            texto_si="Eliminar", texto_no="Cancelar", peligro=True,):
            exito, mensaje = IngresoController.eliminar(int(iid))
            if exito:
                if self.id_sell_editando == int(iid):
                    self.salir_edicion_ingreso()
                self.refresh_table_ingresos()
            else:
                avisar(self,"Error BD", mensaje, tipo="error")

    def salir_edicion_ingreso(self):
        self.id_sell_editando = None
        self.entrada_cantidad.delete(0, tk.END)
        self.btn_registrar_ingreso.configure(text="Registrar")
    def abrir_ventana_corte_quincenal(self):
        CorteQuincenalView(self)
    def abrir_ventana_corte_quincenal(self):
        CorteQuincenalView(
            self,
            id_employee=self.id_employee,
            nombre_usuario=self.nombre_usuario,
        )