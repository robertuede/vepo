from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox
from models.__pycache__.cambiar_pass_model import cambiar_pass
from models.login_model import User
from models.ingreso_model import IngresoModel
from tkcalendar import DateEntry
from models.parametros_model import ParametrosModel
import re


class DashboardVentana:

    def __init__(
        self, root, nombre_usuario, on_registrar_callback=IngresoModel.guardar
    ):
        self.root = root
        self.root.title("Panel Principal - VEPO")
        self.root.geometry("1280x720")
        self.root.resizable(True, True)
        self.root.config(bg="#2b2b2b")

        self.nombre_usuario = nombre_usuario
        self.on_registrar_callback = on_registrar_callback

        # 1. Obtener id_employee y Rol directamente desde la Base de Datos (MVC)
        self.id_employee = IngresoModel.obtener_id_employee_por_username(
            self.nombre_usuario
        )

        id_rol = User.obtener_rol_por_username(self.nombre_usuario)
        # Suponiendo que el id_rol == 1 representa Administrador
        self.es_admin = id_rol == 1

        # Estado del menú lateral
        self.sidebar_visible = False

        # ================= BARRA SUPERIOR (HEADER) =================
        top_bar = tk.Frame(self.root, bg="#1e1e1e", height=50)
        top_bar.pack(side="top", fill="x")
        top_bar.pack_propagate(False)

        self.btn_hamburguesa = tk.Button(
            top_bar,
            text="☰",
            font=("Helvetica", 16, "bold"),
            bg="#1e1e1e",
            fg="white",
            bd=0,
            activebackground="#333333",
            activeforeground="white",
            cursor="hand2",
            command=self.toggle_sidebar,
        )
        self.btn_hamburguesa.pack(side="left", padx=(10, 5))

        lbl_vepo = tk.Label(
            top_bar,
            text="vepo",
            font=("Comic Sans MS", 14, "bold"),
            fg="white",
            bg="#1e1e1e",
        )
        lbl_vepo.pack(side="left", padx=10)

        btn_ingresos = tk.Button(
            top_bar,
            text="Ingresos",
            font=("Helvetica", 10, "bold"),
            bg="#4CAF50",
            fg="black",
            cursor="hand2",
            bd=0,
            padx=12,
            pady=3,
            command=lambda: self.mostrar_vista("ingresos"),
        )
        btn_ingresos.pack(side="left", padx=5)

        btn_egresos = tk.Button(
            top_bar,
            text="Egresos",
            font=("Helvetica", 10, "bold"),
            bg="#FF9800",
            fg="black",
            cursor="hand2",
            bd=0,
            padx=12,
            pady=3,
            command=lambda: self.mostrar_vista("egresos"),
        )
        btn_egresos.pack(side="left", padx=5)

        btn_parametros = tk.Button(
            top_bar,
            text="Parámetros",
            font=("Helvetica", 10, "bold"),
            bg="#25E6A0",
            fg="black",
            cursor="hand2",
            bd=0,
            padx=12,
            pady=3,
            command=lambda: self.mostrar_vista("parametros"),
        )
        btn_parametros.pack(side="left", padx=5)

        lbl_mensaje = tk.Label(
            top_bar,
            text=f"Usuario: {nombre_usuario}",
            font=("Helvetica", 10),
            fg="#cccccc",
            bg="#1e1e1e",
        )
        lbl_mensaje.pack(side="right", padx=15)

        # ================= CONTENEDOR PRINCIPAL =================
        self.body_container = tk.Frame(self.root, bg="#2b2b2b")
        self.body_container.pack(fill="both", expand=True)

        # ================= MENÚ LATERAL DESPLEGABLE (SIDEBAR) =================
        self.sidebar = tk.Frame(self.body_container, bg="#1e1e1e", width=220)

        lbl_menu_title = tk.Label(
            self.sidebar,
            text="OPCIONES",
            font=("Helvetica", 11, "bold"),
            fg="#888888",
            bg="#1e1e1e",
        )
        lbl_menu_title.pack(anchor="w", padx=15, pady=(20, 10))

        # Administrar Usuarios (Habilitado según el Rol consultado en la BD)
        btn_admin_user = tk.Button(
            self.sidebar,
            text="👥  Administrar Usuarios",
            font=("Helvetica", 10),
            bg="#1e1e1e",
            fg="white" if self.es_admin else "#666666",
            bd=0,
            anchor="w",
            padx=15,
            pady=10,
            cursor="hand2" if self.es_admin else "arrow",
            activebackground="#333333" if self.es_admin else "#1e1e1e",
            activeforeground="white" if self.es_admin else "#666666",
            command=self.abrir_administrar_usuarios,
        )
        btn_admin_user.pack(fill="x")

        # Cambiar Contraseña (Modal)
        btn_change_pass = tk.Button(
            self.sidebar,
            text="🔑  Cambiar Contraseña",
            font=("Helvetica", 10),
            bg="#1e1e1e",
            fg="white",
            bd=0,
            anchor="w",
            padx=15,
            pady=10,
            cursor="hand2",
            activebackground="#333333",
            activeforeground="white",
            command=self.abrir_cambiar_contrasena_modal,
        )
        btn_change_pass.pack(fill="x")

        separator = tk.Frame(self.sidebar, bg="#333333", height=1)
        separator.pack(fill="x", padx=10, pady=10)

        btn_cerrar_side = tk.Button(
            self.sidebar,
            text="🚪  Cerrar Sesión",
            font=("Helvetica", 10, "bold"),
            bg="#1e1e1e",
            fg="#f44336",
            bd=0,
            anchor="w",
            padx=15,
            pady=10,
            cursor="hand2",
            activebackground="#333333",
            activeforeground="#f44336",
            command=self.cerrar_sesion,
        )
        btn_cerrar_side.pack(fill="x")

        # ================= ÁREA DE CONTENIDO =================
        self.content_area = tk.Frame(self.body_container, bg="#2b2b2b")
        self.content_area.pack(side="right", fill="both", expand=True)

        # Cierre automático al hacer clic en el área principal
        self.content_area.bind(
            "<Button-1>", self.cerrar_sidebar_si_click_fuera)

        # Cargar vista predeterminada
        self.mostrar_vista("ingresos")

    # ---------------- MÉTODOS DE MENÚ Y NAVEGACIÓN ----------------
    def toggle_sidebar(self):
        if self.sidebar_visible:
            self.sidebar.pack_forget()
            self.sidebar_visible = False
        else:
            self.sidebar.pack(side="left", fill="y", before=self.content_area)
            self.sidebar.pack_propagate(False)
            self.sidebar_visible = True

    def cerrar_sidebar_si_click_fuera(self, event):
        if self.sidebar_visible:
            self.toggle_sidebar()

    def abrir_administrar_usuarios(self):
        if not self.es_admin:
            messagebox.showwarning(
                "Acceso Denegado",
                "No tienes permisos de Administrador para acceder a este módulo.",
            )
            return
        if self.sidebar_visible:
            self.toggle_sidebar()
        messagebox.showinfo(
            "Módulo Usuarios", "Abriendo módulo de administración de usuarios..."
        )

    def abrir_cambiar_contrasena_modal(self):
        if self.sidebar_visible:
            self.toggle_sidebar()

        modal = tk.Toplevel(self.root)
        modal.title("Cambiar Contraseña")
        modal.geometry("380x280")
        modal.resizable(False, False)
        modal.config(bg="#2b2b2b")
        modal.grab_set()

        modal.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 190
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 140
        modal.geometry(f"+{x}+{y}")

        tk.Label(
            modal,
            text="Cambiar Contraseña",
            font=("Helvetica", 12, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(pady=15)

        frame_inputs = tk.Frame(modal, bg="#2b2b2b")
        frame_inputs.pack(padx=20, pady=5, fill="x")

        tk.Label(
            frame_inputs,
            text="Contraseña actual:",
            fg="white",
            bg="#2b2b2b",
            font=("Helvetica", 9),
        ).pack(anchor="w")
        txt_actual = tk.Entry(
            frame_inputs, show="*", bg="#3b3b3b", fg="white", font=("Helvetica", 10)
        )
        txt_actual.pack(fill="x", pady=(0, 10), ipady=3)

        tk.Label(
            frame_inputs,
            text="Nueva contraseña:",
            fg="white",
            bg="#2b2b2b",
            font=("Helvetica", 9),
        ).pack(anchor="w")
        txt_nueva = tk.Entry(
            frame_inputs, show="*", bg="#3b3b3b", fg="white", font=("Helvetica", 10)
        )
        txt_nueva.pack(fill="x", pady=(0, 15), ipady=3)

        def guardar_cambio():
            pass_act = txt_actual.get().strip()
            pass_nue = txt_nueva.get().strip()
            if not pass_act or not pass_nue:
                messagebox.showwarning(
                    "Campos vacíos", "Por favor completa ambos campos.", parent=modal
                )
                return
            messagebox.showinfo(
                "Éxito", "Contraseña actualizada correctamente.", parent=modal
            )
            modal.destroy()

            cambiar_pass_instance = cambiar_pass(self.nombre_usuario)
            cambiar_pass_instance.cambiar_contrasena(pass_nue)

        btn_guardar = tk.Button(
            modal,
            text="Guardar Cambio",
            bg="#245f8a",
            fg="white",
            font=("Helvetica", 10, "bold"),
            bd=0,
            pady=5,
            cursor="hand2",
            command=guardar_cambio,
        )
        btn_guardar.pack(fill="x", padx=20, pady=10)

    def cerrar_sesion(self):
        if messagebox.askyesno(
            "Cerrar Sesión", "¿Estás seguro de que deseas cerrar la sesión?"
        ):
            self.root.destroy()
            from views.login_view import LoginVentana

            root_login = tk.Tk()
            LoginVentana(root_login)
            root_login.mainloop()

    def mostrar_vista(self, tipo):
        for widget in self.content_area.winfo_children():
            widget.destroy()

        if tipo == "ingresos":
            self.construir_vista_ingresos()
        elif tipo == "egresos":
            self.construir_vista_egresos()
        elif tipo == "parametros":
            self.construir_vista_parametros()

    # ---------------- VISTAS DE CONTENIDO ----------------
    def construir_vista_ingresos(self):
        self.content_area.bind(
            "<Button-1>", self.cerrar_sidebar_si_click_fuera)

        lbl_titulo = tk.Label(
            self.content_area,
            text="Registrar Ingreso",
            font=("Helvetica", 14, "bold"),
            fg="white",
            bg="#2b2b2b",
        )
        lbl_titulo.pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = tk.Frame(self.content_area, bg="#2b2b2b")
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

        btn_registrar = tk.Button(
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
        btn_registrar.pack()

        # TABLA DE HISTORIAL DE VENTAS (Cargado directo desde la Base de Datos)
        lbl_historial = tk.Label(
            self.content_area,
            text="Historial de Ventas Guardadas (Base de Datos)",
            font=("Helvetica", 12, "bold"),
            fg="white",
            bg="#2b2b2b",
        )
        lbl_historial.pack(anchor="w", padx=20, pady=(25, 10))

        tabla_frame = tk.Frame(self.content_area, bg="#2b2b2b")
        tabla_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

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

        # Cargar datos desde la base de datos al renderizar la vista
        self.refresh_table_ingresos()

    def refresh_table_ingresos(self):
        """Consulta las ventas registradas en la BD y llena la tabla (Treeview)."""
        for row in self.tree_ingresos.get_children():
            self.tree_ingresos.delete(row)

        ventas = IngresoModel.get_sells(self)

        if ventas:
            for id_employee, fecha, tipo, cantidad in ventas:
                self.tree_ingresos.insert(
                    "", "end", values=(id_employee, fecha, tipo, cantidad)
                )
        else:
            self.tree_ingresos.insert(
                "", "end", values=("No hay registros", "", "", "")
            )

    def accion_registrar_ingreso(self):
        fecha = self.entrada_fecha.get().strip()
        tipo = self.tipo_venta_var.get()
        cantidad = self.entrada_cantidad.get().strip()

        if not cantidad or not cantidad.isdigit():
            messagebox.showerror(
                "Error de Validación",
                "Por favor ingresa un valor entero válido en la cantidad.",
            )
            return

        if self.id_employee is None:
            messagebox.showerror(
                "Error de Usuario",
                "No se pudo recuperar el ID del empleado para guardar la venta.",
            )
            return

        if self.on_registrar_callback:
            exito = self.on_registrar_callback(
                self.id_employee, fecha, tipo, int(cantidad)
            )
            if exito:
                # Refresca la tabla consultando nuevamente los datos insertados en la BD
                self.refresh_table_ingresos()
                self.entrada_cantidad.delete(0, tk.END)
            else:
                messagebox.showerror(
                    "Error BD",
                    "Ocurrió un error al intentar guardar en la base de datos.",
                )

    def construir_vista_egresos(self):
        self.content_area.bind(
            "<Button-1>", self.cerrar_sidebar_si_click_fuera)

        lbl_titulo = tk.Label(
            self.content_area,
            text="Gestión de Egresos",
            font=("Helvetica", 16, "bold"),
            fg="white",
            bg="#2b2b2b",
        )
        lbl_titulo.pack(pady=20)

        lbl_info = tk.Label(
            self.content_area,
            text="Aquí van los registros y formularios de egresos.",
            font=("Helvetica", 11),
            fg="#cccccc",
            bg="#2b2b2b",
        )
        lbl_info.pack(pady=5)

    # VISTA PARAMETROS

    def construir_vista_parametros(self):
        self.content_area.bind(
            "<Button-1>", self.cerrar_sidebar_si_click_fuera)

        lbl_titulo = tk.Label(
            self.content_area,
            text="Registrar Parámetros",
            font=("Helvetica", 14, "bold"),
            fg="white",
            bg="#2b2b2b",
        )
        lbl_titulo.pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = tk.Frame(self.content_area, bg="#2b2b2b")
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

        # 2. HORA (Usando tk.Spinbox nativo para Horas y Minutos)
        frame_hora = tk.Frame(form_frame, bg="#2b2b2b")
        frame_hora.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_hora,
            text="Hora (HH:MM)",
            font=("Helvetica", 10, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(anchor="w", pady=(0, 5))

        caja_hora = tk.Frame(
            frame_hora,
            bg="#3b3b3b",
            highlightbackground="white",
            highlightthickness=1,
        )
        caja_hora.pack(ipady=2)

        ahora = datetime.now()
        vcmd_hora = (self.content_area.register(self.solo_hora), "%P")

        self.spin_hora = tk.Spinbox(
            caja_hora,
            from_=0, to=23,
            wrap=True,                 # de 23 pasa a 00
            format="%02.0f",           # siempre 2 dígitos
            width=3,
            justify="center",
            font=("Helvetica", 11),
            bg="#3b3b3b", fg="white",
            insertbackground="white",
            buttonbackground="#3b3b3b",
            relief="flat", borderwidth=0,
            validate="key",
            validatecommand=vcmd_hora,
        )
        self.spin_hora.pack(side="left")

        tk.Label(
            caja_hora, text=":",
            font=("Helvetica", 11, "bold"),
            fg="white", bg="#3b3b3b",
        ).pack(side="left")

        self.spin_min = tk.Spinbox(
            caja_hora,
            from_=0, to=59,
            wrap=True,
            format="%02.0f",
            width=3,
            justify="center",
            font=("Helvetica", 11),
            bg="#3b3b3b", fg="white",
            insertbackground="white",
            buttonbackground="#3b3b3b",
            relief="flat", borderwidth=0,
            validate="key",
            validatecommand=vcmd_hora,
        )
        self.spin_min.pack(side="left")

        # Valores iniciales = hora actual
        self.spin_hora.delete(0, "end")
        self.spin_hora.insert(0, ahora.strftime("%H"))
        self.spin_min.delete(0, "end")
        self.spin_min.insert(0, ahora.strftime("%M"))

        # 3 Punto de muestreo
        frame_punto_muestreo = tk.Frame(form_frame, bg="#2b2b2b")
        frame_punto_muestreo.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_punto_muestreo,
            text="Punto de muestreo",
            font=("Helvetica", 10, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(anchor="w", pady=(0, 5))

        self.combo_punto_muestreo = ttk.Combobox(
            frame_punto_muestreo,
            values=["Agua Cruda", "Filtro Carbon Activado",
                    "Intercambiador", "Agua Purificada"],
            font=("Helvetica", 11),
            width=22,                 # antes 15: cortaba "Filtro Carbon Activado"
            state="readonly"
        )
        self.combo_punto_muestreo.pack(ipady=4)
        self.combo_punto_muestreo.current(0)

        # 4. Registro de parámetros
        frame_parametros = tk.Frame(form_frame, bg="#2b2b2b")
        frame_parametros.pack(side="left", padx=(0, 20), anchor="n")

        vcmd_decimal = (self.content_area.register(self.solo_decimal), "%P")
        etiquetas = ["Cloro (mg/L)", "pH", "Dureza (mg/L)",
                     "SST (ppm)", "Temperatura (°C)"]
        self.entradas = []
        for i in range(5):
            frame_parametros.grid_columnconfigure(
                i, uniform="param")  # columnas iguales

            tk.Label(
                frame_parametros,
                text=etiquetas[i],
                font=("Helvetica", 10, "bold"),
                fg="white",
                bg="#2b2b2b",
            ).grid(row=0, column=i, sticky="w",
                   padx=(0 if i == 0 else 8, 8), pady=(0, 5))

            e = tk.Entry(
                frame_parametros,
                width=10,
                font=("Helvetica", 11),
                bg="#3b3b3b",
                fg="white",
                insertbackground="white",
                borderwidth=1,
                relief="solid",
                validate="key",
                validatecommand=vcmd_decimal,
            )
            e.grid(row=1, column=i, sticky="ew",
                   padx=(0 if i == 0 else 8, 8), ipady=4)
            self.entradas.append(e)

        self.e_cloro, self.e_ph, self.e_dureza, self.e_sst, self.e_temp = self.entradas

        vcmd_dureza = (self.content_area.register(self.solo_dureza), "%P")
        self.e_dureza.config(validatecommand=vcmd_dureza)

        # Boton Registrar
        frame_boton = tk.Frame(form_frame, bg="#2b2b2b")
        frame_boton.pack(side="left", anchor="s", pady=(22, 0))

        self.boton_registrar = tk.Button(
            frame_boton,
            text="Registrar",
            font=("Helvetica", 11, "bold"),
            bg="#245f8a",
            fg="white",
            cursor="hand2",
            padx=15,
            pady=4,
            command=self.accion_registrar_parametros,
        )
        self.boton_registrar.pack()

        # 5. Historial
        tk.Label(
            self.content_area,
            text="Historial de Parámetros Guardados (Base de Datos)",
            font=("Helvetica", 12, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(anchor="w", padx=20, pady=(20, 5))

        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Treeview", background="#3b3b3b", fieldbackground="#3b3b3b",
                         foreground="white", rowheight=26, font=("Helvetica", 10))
        estilo.configure("Treeview.Heading", background="#1a1a1a", foreground="white",
                         font=("Helvetica", 10, "bold"))

        columnas = ("punto", "empleado", "fecha", "hora",
                    "cloro", "ph", "dureza", "sst", "temp")
        encabezados = ["Punto de muestreo", "ID Empleado", "Fecha", "Hora",
                       "Cloro", "pH", "Dureza", "SST", "Temp"]

        frame_tabla = tk.Frame(self.content_area, bg="#2b2b2b")
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        self.tabla_parametros = ttk.Treeview(
            frame_tabla, columns=columnas, show="headings", height=10)
        for col, texto in zip(columnas, encabezados):
            self.tabla_parametros.heading(col, text=texto)
            self.tabla_parametros.column(col, anchor="center", width=90)
        self.tabla_parametros.column("punto", width=180)

        scroll = ttk.Scrollbar(frame_tabla, orient="vertical",
                               command=self.tabla_parametros.yview)
        self.tabla_parametros.configure(yscrollcommand=scroll.set)
        self.tabla_parametros.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self.cargar_tabla_parametros()

        # funciones y cosillas

    def cargar_tabla_parametros(self):
        for fila in self.tabla_parametros.get_children():
            self.tabla_parametros.delete(fila)

        for registro in ParametrosModel.obtener_parametros():
            valores = []
            for v in registro:
                if v is None:
                    valores.append("-")   # NULL se ve como guion
                else:
                    valores.append(v)
            self.tabla_parametros.insert("", "end", values=valores)

    def accion_registrar_parametros(self):
        try:
            fecha_hora = datetime.strptime(
                f"{self.entrada_fecha.get().strip()} "
                f"{self.spin_hora.get().strip()}:{self.spin_min.get().strip()}",
                "%d/%m/%Y %H:%M")
        except ValueError:
            messagebox.showerror("Error de Validación",
                                 "Fecha u hora inválida.")
            return

        punto_nombre = self.combo_punto_muestreo.get()
        punto_muestreo = self.combo_punto_muestreo.current() + 1

        try:
            cloro = self.a_numero(self.e_cloro)
            ph = self.a_numero(self.e_ph)
            sst = self.a_numero(self.e_sst)
            temp = self.a_numero(self.e_temp)
            dureza_txt, dureza_op, dureza_num = self.analizar_dureza(
                self.e_dureza.get())
        except ValueError:
            messagebox.showerror("Error de Validación",
                                 "Revisa los parámetros: deben ser números válidos "
                                 "(en dureza puedes usar < o > antes del número).")
            return

        if cloro is None and ph is None and dureza_txt is None and sst is None and temp is None:
            messagebox.showerror("Error de Validación",
                                 "Captura al menos un parámetro.")
            return

        # Advertencia NOM-127
        avisos = self.revisar_normas(
            punto_nombre, cloro, ph, dureza_op, dureza_num, sst)
        if avisos:
            seguir = messagebox.askyesno(
                "⚠ Fuera de norma (NOM-127)",
                "\n".join(avisos) + "\n\n¿Guardar de todos modos?")
            if not seguir:
                return

        exito = ParametrosModel.guardar_registro(
            self.id_employee, fecha_hora, punto_muestreo,
            cloro, ph, dureza_txt, sst, temp)

        if exito:
            messagebox.showinfo("Registro Exitoso",
                                "Parámetros registrados correctamente.")
            self.cargar_tabla_parametros()
        else:
            messagebox.showerror("Error de Registro",
                                 "No se pudieron registrar los parámetros. Inténtalo de nuevo.")

    def solo_decimal(self, texto):
        # Acepta vacío, números y un solo punto o coma (ej. 0.5, 7,2)
        if texto == "":
            return True
        partes = texto.replace(",", ".").split(".")
        if len(partes) > 2:
            return False
        for p in partes:
            if p != "" and not (p.isascii() and p.isdigit()):
                return False
        return True

    def solo_dureza(self, texto):
        # Acepta: vacío, 500, 7.5, <10, >500 (un solo símbolo al inicio)
        return re.fullmatch(r"[<>]?\d*([.,]\d*)?", texto) is not None

    def solo_hora(self, texto):
        # Para los spinbox: solo dígitos, máximo 2
        return texto == "" or (texto.isascii() and texto.isdigit() and len(texto) <= 2)

    def a_numero(self, entrada):
        # vacío -> None; si no es número lanza ValueError
        texto = entrada.get().strip().replace(",", ".")
        if texto == "":
            return None
        return float(texto)

    def analizar_dureza(self, texto):
        # Regresa (texto_normalizado, operador, numero). Ej: "<10" -> ("<10", "<", 10.0)
        texto = texto.strip().replace(",", ".")
        if texto == "":
            return None, "", None
        operador = ""
        numero = texto
        if texto[0] in "<>":
            operador = texto[0]
            numero = texto[1:]
        return texto, operador, float(numero)   # ValueError si falta el número

    def revisar_normas(self, punto, cloro, ph, dureza_op, dureza_num, sst):
        # Lista de advertencias según la NOM-127-SSA1-2021 de tu bitácora
        punto = punto.lower()
        avisos = []

        if cloro is not None:
            if punto == "agua cruda" and (cloro < 0.2 or cloro > 1.5):
                avisos.append(
                    f"Cloro ({cloro} mg/L) fuera del rango de 0.2 a 1.5 mg/L en agua cruda.")
            if punto == "agua purificada" and cloro > 0.1:
                avisos.append(
                    f"Cloro ({cloro} mg/L) arriba de 0.1 mg/L en agua purificada.")

        if ph is not None and (ph < 6.5 or ph > 8.5):
            avisos.append(f"pH ({ph}) fuera del rango de 6.5 a 8.5.")

        if dureza_num is not None:
            if dureza_op == ">":
                excede = dureza_num >= 500
            else:
                excede = dureza_num > 500
            if excede:
                avisos.append(
                    "Dureza arriba del máximo permisible de 500 mg/L.")

        if sst is not None and punto == "agua purificada" and (sst < 10 or sst > 20):
            avisos.append(
                f"SST ({sst} ppm) fuera del rango de 10 a 20 ppm en agua purificada.")

        return avisos
