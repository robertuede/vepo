import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from models.ingreso_model import IngresoModel
from controllers.ingreso_controller import IngresoController
from views.corte_quincenal_view import CorteQuincenalView
class IngresosView(tk.Frame):
    def __init__(
        self,
        parent,
        nombre_usuario,
        id_employee,
        on_cerrar_sidebar=None,
    ):
        super().__init__(parent, bg="#2b2b2b")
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

        lbl_titulo = tk.Label(
            self,
            text="Registrar Ingreso",
            font=("Helvetica", 14, "bold"),
            fg="white",
            bg="#2b2b2b",
        )
        lbl_titulo.pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = tk.Frame(self, bg="#2b2b2b")
        form_frame.pack(anchor="w", padx=20, pady=5)

        # 1. FECHA
        frame_fecha = tk.Frame(form_frame, bg="#2b2b2b")
        frame_fecha.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_fecha,
            text="Fecha (dd/mm/aaaa)",
            font=("Helvetica", 10, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_fecha = DateEntry(
            frame_fecha,
            font=("Helvetica", 11),
            width=15,
            bg="#3b3b3b",
            fg="white",
            date_pattern="dd/mm/yyyy",
            insertbackground="white",
            borderwidth=1,
            relief="solid",
        )
        self.entrada_fecha.pack(ipady=4)

        # 2. TIPO DE VENTA
        frame_tipo = tk.Frame(form_frame, bg="#2b2b2b")
        frame_tipo.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_tipo,
            text="Tipo de venta",
            font=("Helvetica", 10, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(anchor="w", pady=(0, 5))

        self.tipo_venta_var = tk.StringVar(value="Ventana")
        opciones_venta = ["Ventana", "Ruta", "Garrafones"]
        for opc in opciones_venta:
            rb = tk.Radiobutton(
                frame_tipo,
                text=opc,
                variable=self.tipo_venta_var,
                value=opc,
                font=("Helvetica", 10),
                fg="white",
                bg="#2b2b2b",
                selectcolor="#3b3b3b",
                activebackground="#2b2b2b",
                activeforeground="white",
            )
            rb.pack(anchor="w", pady=2)

        # 3. CANTIDAD
        frame_cantidad = tk.Frame(form_frame, bg="#2b2b2b")
        frame_cantidad.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_cantidad,
            text="Cantidad",
            font=("Helvetica", 10, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_cantidad = tk.Entry(
            frame_cantidad,
            font=("Helvetica", 11),
            width=15,
            bg="#3b3b3b",
            fg="white",
            insertbackground="white",
            borderwidth=1,
            relief="solid",
        )
        self.entrada_cantidad.pack(ipady=4)

        # 4. BOTÓN REGISTRAR
        frame_boton = tk.Frame(form_frame, bg="#2b2b2b")
        frame_boton.pack(side="left", anchor="s", pady=(22, 0))

        self.btn_registrar_ingreso = tk.Button(
            frame_boton,
            text="Registrar",
            font=("Helvetica", 11, "bold"),
            bg="#245f8a",
            fg="white",
            cursor="hand2",
            padx=15,
            pady=4,
            command=self.accion_registrar_ingreso,
        )
        self.btn_registrar_ingreso.pack()

        # TABLA DE HISTORIAL DE VENTAS
        self.btn_historial = tk.Button(
            self,
            text="Ver historial ▼",
            font=("Helvetica", 11, "bold"),
            bg="#3b3b3b",
            fg="white",
            cursor="hand2",
            padx=15,
            pady=4,
            command=self.alternar_historial_ingresos,
        )
        self.btn_historial.pack(anchor="w", padx=20, pady=(25, 10))

        self.frame_historial = tk.Frame(self, bg="#2b2b2b")

        tabla_frame = tk.Frame(self.frame_historial, bg="#2b2b2b")
        tabla_frame.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#3b3b3b",
            foreground="white",
            fieldbackground="#3b3b3b",
            rowheight=25,
        )
        style.configure(
            "Treeview.Heading",
            background="#1e1e1e",
            foreground="white",
            font=("Helvetica", 10, "bold"),
        )
        style.map("Treeview", background=[("selected", "#245f8a")])

        columnas = ("id_employee", "fecha", "tipo", "cantidad")
        self.tree_ingresos = ttk.Treeview(
            tabla_frame, columns=columnas, show="headings", height=8
        )

        self.tree_ingresos.heading("id_employee", text="ID Empleado")
        self.tree_ingresos.heading("fecha", text="Fecha")
        self.tree_ingresos.heading("tipo", text="Tipo de Venta")
        self.tree_ingresos.heading("cantidad", text="Cantidad")

        self.tree_ingresos.column("id_employee", anchor="center", width=100)
        self.tree_ingresos.column("fecha", anchor="center", width=150)
        self.tree_ingresos.column("tipo", anchor="center", width=200)
        self.tree_ingresos.column("cantidad", anchor="center", width=150)

        scrollbar = ttk.Scrollbar(
            tabla_frame, orient="vertical", command=self.tree_ingresos.yview
        )
        self.tree_ingresos.configure(yscroll=scrollbar.set)

        self.tree_ingresos.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        frame_botones = tk.Frame(self.frame_historial, bg="#2b2b2b")
        frame_botones.pack(anchor="w", padx=20, pady=(0, 15))

        tk.Button(
            frame_botones,
            text="Editar seleccionado",
            bg="#1f5f8b",
            fg="white",
            font=("Helvetica", 10, "bold"),
            cursor="hand2",
            command=self.iniciar_edicion_ingreso,
        ).pack(side="left", padx=(0, 10))
        tk.Button(
            frame_botones,
            text="Eliminar seleccionado",
            bg="#8b0000",
            fg="white",
            font=("Helvetica", 10, "bold"),
            cursor="hand2",
            command=self.eliminar_ingreso,
        ).pack(side="left", padx=(0, 10))
        tk.Button(
            frame_botones,
            text="Cancelar edición",
            bg="#3b3b3b",
            fg="white",
            font=("Helvetica", 10),
            cursor="hand2",
            command=self.salir_edicion_ingreso,
        ).pack(side="left")

        self.refresh_table_ingresos()
        frame_acciones_tabla = tk.Frame(self, bg="#2b2b2b")
        frame_acciones_tabla.pack(anchor="w", padx=20, pady=(25, 10))

        self.btn_historial = tk.Button(
            frame_acciones_tabla,
            text="Ver historial ▼",
            font=("Helvetica", 11, "bold"),
            bg="#3b3b3b",
            fg="white",
            cursor="hand2",
            padx=15,
            pady=4,
            command=self.alternar_historial_ingresos,
        )
        self.btn_historial.pack(side="left", padx=(0, 10))

        self.btn_corte_quincenal = tk.Button(
            frame_acciones_tabla,
            text="Corte quincenal",
            font=("Helvetica", 11, "bold"),
            bg="#1f5f8b",
            fg="white",
            cursor="hand2",
            padx=15,
            pady=4,
            command=self.abrir_ventana_corte_quincenal,
        )
        self.btn_corte_quincenal.pack(side="left")
    def alternar_historial_ingresos(self):
        if self.historial_visible:
            self.frame_historial.pack_forget()
            self.btn_historial.config(text="Ver historial ▼")
            self.historial_visible = False
        else:
            self.frame_historial.pack(fill="both", expand=True)
            self.btn_historial.config(text="Ocultar historial ▲")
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
            messagebox.showerror(titulo_error, mensaje)

    def iniciar_edicion_ingreso(self):
        seleccion = self.tree_ingresos.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un registro para editar.")
            return

        iid = seleccion[0]
        if iid not in self.ventas:
            return

        id_sell, _id_emp, fecha, tipo, cantidad = self.ventas[iid]
        ok, fecha_obj, error_msg = IngresoController.parsear_fecha_edicion(fecha)
        if not ok:
            messagebox.showerror("Error de fecha", error_msg)
            return

        self.id_sell_editando = id_sell
        self.entrada_fecha.set_date(fecha_obj)
        self.tipo_venta_var.set(str(tipo))
        self.entrada_cantidad.delete(0, tk.END)
        self.entrada_cantidad.insert(0, str(cantidad))
        self.btn_registrar_ingreso.config(text="Actualizar")
    def eliminar_ingreso(self):
        seleccion = self.tree_ingresos.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un registro para eliminar.")
            return

        iid = seleccion[0]
        if iid not in self.ventas:
            return

        if messagebox.askyesno("Confirmar", "¿Deseas eliminar el registro seleccionado?"):
            exito, mensaje = IngresoController.eliminar(int(iid))
            if exito:
                if self.id_sell_editando == int(iid):
                    self.salir_edicion_ingreso()
                self.refresh_table_ingresos()
            else:
                messagebox.showerror("Error BD", mensaje)

    def salir_edicion_ingreso(self):
        self.id_sell_editando = None
        self.entrada_cantidad.delete(0, tk.END)
        self.btn_registrar_ingreso.config(text="Registrar")
    def abrir_ventana_corte_quincenal(self):
        CorteQuincenalView(self)