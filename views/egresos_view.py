import tkinter as tk
from tkinter import messagebox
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
        self.id_egreso_seleccionado = None
        self.egresos = {}
        self._filas_ui = {}
        self._labels_razon = []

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
            width=36,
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

        # HISTORIAL DE EGRESOS AUTOAJUSTABLE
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
        self.btn_historial.pack(anchor="w", padx=20, pady=(20, 10))

        self.frame_historial = tk.Frame(self, bg="#2b2b2b")

        contenedor_scroll = tk.Frame(self.frame_historial, bg="#2b2b2b")
        contenedor_scroll.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        self.canvas_historial = tk.Canvas(
            contenedor_scroll,
            bg="#242424",
            highlightthickness=1,
            highlightbackground="#444444",
        )
        scrollbar_y = tk.Scrollbar(
            contenedor_scroll, orient="vertical", command=self.canvas_historial.yview
        )
        self.canvas_historial.configure(yscrollcommand=scrollbar_y.set)

        scrollbar_y.pack(side="right", fill="y")
        self.canvas_historial.pack(side="left", fill="both", expand=True)

        self.inner_historial = tk.Frame(self.canvas_historial, bg="#242424")
        self._canvas_window_id = self.canvas_historial.create_window(
            (0, 0), window=self.inner_historial, anchor="nw"
        )

        self.inner_historial.bind("<Configure>", self._actualizar_scroll_region)
        self.canvas_historial.bind("<Configure>", self._ajustar_ancho_filas)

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

    def _actualizar_scroll_region(self, _event=None):
        self.canvas_historial.configure(scrollregion=self.canvas_historial.bbox("all"))

    def _ajustar_ancho_filas(self, event):
        ancho_canvas = max(event.width - 4, 300)
        self.canvas_historial.itemconfigure(self._canvas_window_id, width=ancho_canvas)

        # Dejamos ~260 px para ID Empleado, Fecha y Cantidad
        wrap_razon = max(ancho_canvas - 280, 180)
        for lbl in self._labels_razon:
            if lbl.winfo_exists():
                lbl.configure(wraplength=wrap_razon)

    def _seleccionar_fila(self, iid):
        self.id_egreso_seleccionado = iid
        for key, fila_frame in self._filas_ui.items():
            bg_color = "#245f8a" if key == iid else "#3b3b3b"
            if fila_frame.winfo_exists():
                self._pintar_fila(fila_frame, bg_color)

    def _pintar_fila(self, widget, bg_color):
        try:
            widget.configure(bg=bg_color)
        except tk.TclError:
            pass
        for hijo in widget.winfo_children():
            self._pintar_fila(hijo, bg_color)

    def alternar_historial_egresos(self):
        if self.historial_visible:
            self.frame_historial.pack_forget()
            self.btn_historial.config(text="Ver historial ▼")
            self.historial_visible = False
        else:
            self.frame_historial.pack(fill="both", expand=True)
            self.btn_historial.config(text="Ocultar historial ▲")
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

        egresos = EgresoController.listar_egresos()

        if not egresos:
            tk.Label(
                self.inner_historial,
                text="No hay registros",
                font=("Helvetica", 10),
                fg="#cccccc",
                bg="#242424",
                pady=14,
            ).pack(fill="x")
            return

        ancho_actual = max(self.canvas_historial.winfo_width() - 4, 600)
        wrap_razon = max(ancho_actual - 280, 180)

        for id_egreso, id_employee, fecha, reason, cantidad in egresos:
            iid = str(id_egreso)
            self.egresos[iid] = (id_egreso, id_employee, fecha, reason, cantidad)

            fila = tk.Frame(
                self.inner_historial,
                bg="#3b3b3b",
                highlightbackground="#242424",
                highlightthickness=1,
            )
            fila.pack(fill="x", padx=4, pady=2)
            self._filas_ui[iid] = fila

            lbl_emp = tk.Label(
                fila,
                text=f"Emp: {id_employee}",
                font=("Helvetica", 10, "bold"),
                fg="white",
                bg="#3b3b3b",
                width=10,
                anchor="center",
                padx=6,
                pady=8,
            )
            lbl_emp.pack(side="left", anchor="n")

            lbl_fecha = tk.Label(
                fila,
                text=str(fecha),
                font=("Helvetica", 10),
                fg="white",
                bg="#3b3b3b",
                width=11,
                anchor="center",
                padx=6,
                pady=8,
            )
            lbl_fecha.pack(side="left", anchor="n")

            lbl_razon = tk.Label(
                fila,
                text=str(reason or ""),
                font=("Helvetica", 10),
                fg="white",
                bg="#3b3b3b",
                justify="left",
                anchor="w",
                wraplength=wrap_razon,
                padx=8,
                pady=8,
            )
            lbl_razon.pack(side="left", fill="x", expand=True)
            self._labels_razon.append(lbl_razon)

            lbl_cant = tk.Label(
                fila,
                text=str(cantidad),
                font=("Helvetica", 10, "bold"),
                fg="white",
                bg="#3b3b3b",
                width=11,
                anchor="e",
                padx=8,
                pady=8,
            )
            lbl_cant.pack(side="right", anchor="n")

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
            messagebox.showerror(titulo_error, mensaje)

    def iniciar_edicion_egreso(self):
        iid = self.id_egreso_seleccionado
        if not iid or iid not in self.egresos:
            messagebox.showwarning("Aviso", "Selecciona un registro para editar.")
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
        iid = self.id_egreso_seleccionado
        if not iid or iid not in self.egresos:
            messagebox.showwarning("Aviso", "Selecciona un registro para eliminar.")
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