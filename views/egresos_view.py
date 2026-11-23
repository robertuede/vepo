import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from controllers.egreso_controller import EgresoController


class EgresosView(tk.Frame):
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
        self.id_egreso_editando = None
        self.egresos = {}

        self._construir_ui()

    def _construir_ui(self):
        if self.on_cerrar_sidebar:
            self.bind("<Button-1>", lambda e: self.on_cerrar_sidebar())

        lbl_titulo = tk.Label(
            self,
            text="Registrar Egreso",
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

        # 2. RAZÓN DEL EGRESO
        frame_razon = tk.Frame(form_frame, bg="#2b2b2b")
        frame_razon.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_razon,
            text="Razón",
            font=("Helvetica", 10, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_razon = tk.Entry(
            frame_razon,
            font=("Helvetica", 11),
            width=24,
            bg="#3b3b3b",
            fg="white",
            insertbackground="white",
            borderwidth=1,
            relief="solid",
        )
        self.entrada_razon.pack(ipady=4)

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

        self.btn_registrar_egreso = tk.Button(
            frame_boton,
            text="Registrar",
            font=("Helvetica", 11, "bold"),
            bg="#245f8a",
            fg="white",
            cursor="hand2",
            padx=15,
            pady=4,
            command=self.accion_registrar_egreso,
        )
        self.btn_registrar_egreso.pack()

        # TABLA DE HISTORIAL DE EGRESOS
        self.btn_historial = tk.Button(
            self,
            text="Ver historial ▼",
            font=("Helvetica", 11, "bold"),
            bg="#3b3b3b",
            fg="white",
            cursor="hand2",
            padx=15,
            pady=4,
            command=self.alternar_historial_egresos,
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

        columnas = ("id_employee", "fecha", "razon", "cantidad")
        self.tree_egresos = ttk.Treeview(
            tabla_frame, columns=columnas, show="headings", height=8
        )

        self.tree_egresos.heading("id_employee", text="ID Empleado")
        self.tree_egresos.heading("fecha", text="Fecha")
        self.tree_egresos.heading("razon", text="Razón")
        self.tree_egresos.heading("cantidad", text="Cantidad")

        self.tree_egresos.column("id_employee", anchor="center", width=110)
        self.tree_egresos.column("fecha", anchor="center", width=140)
        self.tree_egresos.column("razon", anchor="w", width=240)
        self.tree_egresos.column("cantidad", anchor="center", width=130)

        scrollbar = ttk.Scrollbar(
            tabla_frame, orient="vertical", command=self.tree_egresos.yview
        )
        self.tree_egresos.configure(yscroll=scrollbar.set)

        self.tree_egresos.pack(side="left", fill="both", expand=True)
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
            command=self.iniciar_edicion_egreso,
        ).pack(side="left", padx=(0, 10))
        tk.Button(
            frame_botones,
            text="Eliminar seleccionado",
            bg="#8b0000",
            fg="white",
            font=("Helvetica", 10, "bold"),
            cursor="hand2",
            command=self.eliminar_egreso,
        ).pack(side="left", padx=(0, 10))
        tk.Button(
            frame_botones,
            text="Cancelar edición",
            bg="#3b3b3b",
            fg="white",
            font=("Helvetica", 10),
            cursor="hand2",
            command=self.salir_edicion_egreso,
        ).pack(side="left")

        self.refresh_table_egresos()

    def alternar_historial_egresos(self):
        if self.historial_visible:
            self.frame_historial.pack_forget()
            self.btn_historial.config(text="Ver historial ▼")
            self.historial_visible = False
        else:
            self.frame_historial.pack(fill="both", expand=True)
            self.btn_historial.config(text="Ocultar historial ▲")
            self.historial_visible = True

    def refresh_table_egresos(self):
        for row in self.tree_egresos.get_children():
            self.tree_egresos.delete(row)
        self.egresos = {}

        egresos = EgresoController.listar_egresos()

        if egresos:
            for id_egreso, id_employee, fecha, reason, cantidad in egresos:
                self.egresos[str(id_egreso)] = (
                    id_egreso,
                    id_employee,
                    fecha,
                    reason,
                    cantidad,
                )
                self.tree_egresos.insert(
                    "",
                    "end",
                    iid=str(id_egreso),
                    values=(id_employee, fecha, reason, cantidad),
                )
        else:
            self.tree_egresos.insert(
                "", "end", values=("No hay registros", "", "", "")
            )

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
            messagebox.showerror(titulo_error, mensaje)

    def iniciar_edicion_egreso(self):
        seleccion = self.tree_egresos.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un registro para editar.")
            return

        iid = seleccion[0]
        if iid not in self.egresos:
            return

        id_egreso, _id_emp, fecha, reason, cantidad = self.egresos[iid]
        ok, fecha_obj, error_msg = EgresoController.parsear_fecha_edicion(fecha)
        if not ok:
            messagebox.showerror("Error de fecha", error_msg)
            return

        self.id_egreso_editando = id_egreso
        self.entrada_fecha.set_date(fecha_obj)
        self.entrada_razon.delete(0, tk.END)
        self.entrada_razon.insert(0, str(reason or ""))
        self.entrada_cantidad.delete(0, tk.END)
        self.entrada_cantidad.insert(0, str(cantidad))
        self.btn_registrar_egreso.config(text="Actualizar")

    def eliminar_egreso(self):
        seleccion = self.tree_egresos.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un registro para eliminar.")
            return

        iid = seleccion[0]
        if iid not in self.egresos:
            return

        if messagebox.askyesno("Confirmar", "¿Deseas eliminar el registro seleccionado?"):
            exito, mensaje = EgresoController.eliminar(int(iid))
            if exito:
                if self.id_egreso_editando == int(iid):
                    self.salir_edicion_egreso()
                self.refresh_table_egresos()
            else:
                messagebox.showerror("Error BD", mensaje)

    def salir_edicion_egreso(self):
        self.id_egreso_editando = None
        self.entrada_razon.delete(0, tk.END)
        self.entrada_cantidad.delete(0, tk.END)
        self.btn_registrar_egreso.config(text="Registrar")