from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox
from models.login_model import User
from models.ingreso_model import IngresoModel
from tkcalendar import DateEntry
from models.parametros_model import ParametrosModel
import re
from styles import theme

class DashboardVentana:

    def __init__(
        self, root, nombre_usuario, on_registrar_callback=IngresoModel.guardar
    ):
        self.root = root
        self.root.title("Panel Principal - VEPO")
        self.root.geometry("1280x720")
        self.root.resizable(True, True)
        self.root.config(bg=theme.COLOR_FONDO)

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
        top_bar = tk.Frame(self.root, bg=theme.COLOR_BORDE, height=50)
        top_bar.pack(side="top", fill="x")
        top_bar.pack_propagate(False)

        self.btn_hamburguesa = tk.Button(
            top_bar,
            text="☰",
            font=(theme.FUENTE, 16, "bold"),
            bg=theme.COLOR_BORDE,
            fg=theme.COLOR_TARJETA,
            bd=0,
            activebackground=theme.COLOR_BOTON_HOVER,
            activeforeground="white",
            cursor="hand2",
            command=self.toggle_sidebar,
        )
        self.btn_hamburguesa.pack(side="left", padx=(10, 5))

        lbl_vepo = tk.Label(
            top_bar,
            text="VEPO",
            font=(theme.FUENTE, 14, "bold"),
            fg=theme.COLOR_TARJETA,
            bg=theme.COLOR_BORDE,
        )
        lbl_vepo.pack(side="left", padx=10)

        btn_ingresos = tk.Button(
            top_bar,
            text="Ingresos",
            font=(theme.FUENTE, 10, "bold"),
            bg=theme.COLOR_TEXTO_SUAVE,
            fg=theme.COLOR_BORDE,
            activebackground=theme.COLOR_BOTON_HOVER,
            activeforeground="white",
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
            font=(theme.FUENTE, 10, "bold"),
            bg=theme.COLOR_TEXTO_SUAVE,
            fg=theme.COLOR_BORDE,
            activebackground=theme.COLOR_BOTON_HOVER,
            activeforeground="white",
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
            font=(theme.FUENTE, 10, "bold"),
            bg=theme.COLOR_TEXTO_SUAVE,
            fg=theme.COLOR_BORDE,
            activebackground=theme.COLOR_BOTON_HOVER,
            activeforeground="white",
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
            fg=theme.COLOR_TARJETA,
            bg=theme.COLOR_BORDE,
        )
        lbl_mensaje.pack(side="right", padx=15)

        # ================= CONTENEDOR PRINCIPAL =================
        self.body_container = tk.Frame(self.root, bg=theme.COLOR_FONDO)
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
            fg=theme.COLOR_TEXTO if self.es_admin else "#666666",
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
            fg=theme.COLOR_TEXTO,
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
            font=(theme.FUENTE, 10, "bold"),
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
        self.content_area = tk.Frame(self.body_container, 
                                     bg=theme.COLOR_FONDO)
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
        modal.config(bg=theme.COLOR_TARJETA)
        modal.grab_set()

        modal.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 190
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 140
        modal.geometry(f"+{x}+{y}")

        tk.Label(
            modal,
            text="Cambiar Contraseña",
            font=("Helvetica", 12, "bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
        ).pack(pady=15)

        frame_inputs = tk.Frame(modal, bg=theme.COLOR_TARJETA)
        frame_inputs.pack(padx=20, pady=5, fill="x")

        tk.Label(
            frame_inputs,
            text="Contraseña actual:",
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
            font=("Helvetica", 9),
        ).pack(anchor="w")
        txt_actual = tk.Entry(
            frame_inputs, show="*", bg=theme.COLOR_CAMPO, fg=theme.COLOR_TEXTO, font=("Helvetica", 10)
        )
        txt_actual.pack(fill="x", pady=(0, 10), ipady=3)

        tk.Label(
            frame_inputs,
            text="Nueva contraseña:",
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
            font=("Helvetica", 9),
        ).pack(anchor="w")
        txt_nueva = tk.Entry(
            frame_inputs, show="*", bg=theme.COLOR_CAMPO, fg=theme.COLOR_TEXTO, font=("Helvetica", 10)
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
            fg=theme.COLOR_TEXTO,
            font=(theme.FUENTE, 10, "bold"),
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

        self.id_sell_editando = None
        self.ventas = {}

        lbl_titulo = tk.Label(
            self.content_area,
            text="Registrar Ingreso",
            font=(theme.FUENTE, 18, "bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_FONDO
        )
        lbl_titulo.pack(anchor="w", padx=20, pady=(15, 10))
        card = tk.Frame(
            self.content_area,
            bg=theme.COLOR_TARJETA,
            bd=1,
            relief="solid"
        )

        card.pack(
            anchor="w",
            padx=30,
            pady=(0,20)
        )
        


        form_frame = tk.Frame(self.content_area, bg=theme.COLOR_TARJETA)
        form_frame.pack(padx=20, pady=20)

        # 1. FECHA
        frame_fecha = tk.Frame(form_frame, bg=theme.COLOR_TARJETA)
        frame_fecha.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_fecha,
            text="Fecha (dd/mm/aaaa)",
            font=(theme.FUENTE, 10, "bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_fecha = DateEntry(
            frame_fecha,
            font=(theme.FUENTE, 11),
            width=15,
            bg=theme.COLOR_CAMPO,
            fg=theme.COLOR_TEXTO,
            date_pattern="dd/mm/yyyy",
            insertbackground=theme.COLOR_TEXTO,
            borderwidth=1,
            relief="solid",
        )
        self.entrada_fecha.pack(ipady=4)

        # 2. TIPO DE VENTA
        frame_tipo = tk.Frame(form_frame, bg=theme.COLOR_TARJETA)
        frame_tipo.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_tipo,
            text="Tipo de venta",
            font=(theme.FUENTE, 10, "bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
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
                fg=theme.COLOR_TEXTO,
                bg=theme.COLOR_TARJETA,
                selectcolor=theme.COLOR_TARJETA,
                activebackground=theme.COLOR_TARJETA,
                activeforeground=theme.COLOR_TEXTO
            )
            rb.pack(anchor="w", pady=2)

        # 3. CANTIDAD
        frame_cantidad = tk.Frame(form_frame, bg=theme.COLOR_TARJETA)
        frame_cantidad.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_cantidad,
            text="Cantidad",
            font=(theme.FUENTE, 10, "bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_cantidad = tk.Entry(
            frame_cantidad,
            font=(theme.FUENTE, 11),
            width=15,
            bg=theme.COLOR_CAMPO,
            fg=theme.COLOR_TEXTO,
            insertbackground=theme.COLOR_TEXTO,
            borderwidth=1,
            relief="solid",
        )
        self.entrada_cantidad.pack(ipady=4)

        # 4. BOTÓN REGISTRAR
        frame_boton = tk.Frame(form_frame, bg=theme.COLOR_TARJETA)
        frame_boton.pack(side="left", anchor="s", pady=(22, 0))

        self.btn_registrar_ingreso = tk.Button(
            frame_boton,
            text="Registrar",
            font=(theme.FUENTE, 11, "bold"),
            bg=theme.COLOR_BOTON,
            fg="white",
            activebackground=theme.COLOR_BOTON_HOVER,
            activeforeground="white",
            cursor="hand2",
            bd=0,
            padx=15,
            pady=8,
            command=self.accion_registrar_ingreso,
        )
        self.btn_registrar_ingreso.pack()

        # TABLA DE HISTORIAL DE VENTAS (Cargado directo desde la Base de Datos)
        lbl_historial = tk.Label(
            self.content_area,
            text="Historial de Ventas Guardadas (Base de Datos)",
            font=(theme.FUENTE, 12, "bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_FONDO,
        )
        lbl_historial.pack(anchor="w", padx=20, pady=(25, 10))
        card_tabla = tk.Frame(
            self.content_area,
            bg=theme.COLOR_TARJETA,
            bd=1,
            relief="solid"
        )

        card_tabla.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0,20)
        )

        tabla_frame = tk.Frame(self.content_area, bg=theme.COLOR_TARJETA)
        tabla_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
                background="white",
                foreground=theme.COLOR_TEXTO,
                fieldbackground="white",
                rowheight=30,
                font=(theme.FUENTE, 10)
        )
        style.configure(
            "Treeview.Heading",
            background=theme.COLOR_BOTON,
            foreground="white",
            font=(theme.FUENTE, 10, "bold")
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

        frame_botones = tk.Frame(self.content_area, bg=theme.COLOR_FONDO)
        frame_botones.pack(anchor="w", padx=20, pady=(0, 15))

        tk.Button(frame_botones, text="Editar seleccionado", bg=theme.COLOR_BOTON, fg="white",
                  font=(theme.FUENTE, 10, "bold"), cursor="hand2",
                  command=self.iniciar_edicion_ingreso).pack(side="left", padx=(0, 10))
        tk.Button(frame_botones, text="Eliminar seleccionado", bg=theme.COLOR_PELIGRO, fg="white",
                  font=(theme.FUENTE, 10, "bold"), cursor="hand2",
                  command=self.eliminar_ingreso).pack (side="left", padx=(0, 10))
        tk.Button(frame_botones, text="Cancelar edición", bg=theme.COLOR_TEXTO_SUAVE, fg=theme.COLOR_BORDE,
                  font=(theme.FUENTE, 10), cursor="hand2",
                  command=self.salir_edicion_ingreso).pack(side="left")

        # Cargar datos desde la base de datos al renderizar la vista
        self.refresh_table_ingresos()

    def refresh_table_ingresos(self):
        """Consulta las ventas registradas en la BD y llena la tabla (Treeview)."""
        for row in self.tree_ingresos.get_children():
            self.tree_ingresos.delete(row)
        self.ventas = {}

        ventas = IngresoModel.get_sells(self)

        if ventas:
            for id_sell, id_employee, fecha, tipo, cantidad in ventas:
                self.ventas[str(id_sell)] = (
                    id_sell, id_employee, fecha, tipo, cantidad)
                self.tree_ingresos.insert(
                    "", "end", iid=str(id_sell),
                    values=(id_employee, fecha, tipo, cantidad)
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

        if self.id_sell_editando is None:
            if self.on_registrar_callback:
                exito = self.on_registrar_callback(
                    self.id_employee, fecha, tipo, int(cantidad)
                )
            else:
                exito = False
        else:
            exito = IngresoModel.actualizar(
                self.id_sell_editando, fecha, tipo, int(cantidad)
            )

        if exito:
            # limpia la cantidad y regresa el botón a "Registrar"
            self.salir_edicion_ingreso()
            self.refresh_table_ingresos()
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
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
        )
        lbl_titulo.pack(pady=20)

        lbl_info = tk.Label(
            self.content_area,
            text="Aquí van los registros y formularios de egresos.",
            font=("Helvetica", 11),
            fg="#cccccc",
            bg=theme.COLOR_TARJETA,
        )
        lbl_info.pack(pady=5)

    # VISTA PARAMETROS

    def construir_vista_parametros(self):
        self.content_area.bind(
            "<Button-1>", self.cerrar_sidebar_si_click_fuera)
        self.id_editando = None
        self.registros = {}
        self.historial_visible = False

        lbl_titulo = tk.Label(
            self.content_area,
            text="Registrar Parámetros",
            font=("Helvetica", 14, "bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
        )
        lbl_titulo.pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = tk.Frame(self.content_area, bg=theme.COLOR_TARJETA)
        form_frame.pack(anchor="w", padx=20, pady=5)

        # 1. FECHA
        frame_fecha = tk.Frame(form_frame, bg=theme.COLOR_TARJETA)
        frame_fecha.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_fecha,
            text="Fecha (dd/mm/aaaa)",
            font=(theme.FUENTE, 10, "bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
        ).pack(anchor="w", pady=(0, 5))

        self.entrada_fecha = DateEntry(
            frame_fecha,
            font=("Helvetica", 11),
            width=15,
            bg=theme.COLOR.CAMPO,
            fg=theme.COLOR_TEXTO,
            date_pattern="dd/mm/yyyy",
            insertbackground="white",
            borderwidth=1,
            relief="solid",
        )
        self.entrada_fecha.pack(ipady=4)

        # 2. HORA (Usando tk.Spinbox nativo para Horas y Minutos)
        frame_hora = tk.Frame(form_frame, bg=theme.COLOR_TARJETA)
        frame_hora.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_hora,
            text="Hora (HH:MM)",
            font=(theme.FUENTE, 10, "bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
        ).pack(anchor="w", pady=(0, 5))

        caja_hora = tk.Frame(
            frame_hora,
            bg=theme.COLOR.CAMPO,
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
            bg=theme.COLOR.CAMPO, fg=theme.COLOR_TEXTO,
            insertbackground="white",
            buttonbackground=theme.COLOR.CAMPO,
            relief="flat", borderwidth=0,
            validate="key",
            validatecommand=vcmd_hora,
        )
        self.spin_hora.pack(side="left")

        tk.Label(
            caja_hora, text=":",
            font=("Helvetica", 11, "bold"),
            fg=theme.COLOR_TEXTO, bg=theme.COLOR.CAMPO,
        ).pack(side="left")

        self.spin_min = tk.Spinbox(
            caja_hora,
            from_=0, to=59,
            wrap=True,
            format="%02.0f",
            width=3,
            justify="center",
            font=("Helvetica", 11),
            bg=theme.COLOR.CAMPO, fg=theme.COLOR_TEXTO,
            insertbackground="white",
            buttonbackground=theme.COLOR.CAMPO,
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
        frame_punto_muestreo = tk.Frame(form_frame, bg=theme.COLOR_TARJETA)
        frame_punto_muestreo.pack(side="left", padx=(0, 20), anchor="n")

        tk.Label(
            frame_punto_muestreo,
            text="Punto de muestreo",
            font=(theme.FUENTE, 10, "bold"),
            fg=theme.COLOR_TEXTO,
            bg=theme.COLOR_TARJETA,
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
        frame_parametros = tk.Frame(form_frame, bg=theme.COLOR_TARJETA)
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
                font=(theme.FUENTE, 10, "bold"),
                fg=theme.COLOR_TEXTO,
                bg=theme.COLOR_TARJETA,
            ).grid(row=0, column=i, sticky="w",
                   padx=(0 if i == 0 else 8, 8), pady=(0, 5))

            e = tk.Entry(
                frame_parametros,
                width=10,
                font=("Helvetica", 11),
                bg=theme.COLOR.CAMPO,
                fg=theme.COLOR_TEXTO,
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
        frame_boton = tk.Frame(form_frame, bg=theme.COLOR_TARJETA)
        frame_boton.pack(side="left", anchor="s", pady=(22, 0))

        self.btn_registrar = tk.Button(
            frame_boton,
            text="Registrar",
            font=("Helvetica", 11, "bold"),
            bg="#245f8a",
            fg=theme.COLOR_TEXTO,
            cursor="hand2",
            padx=15,
            pady=4,
            command=self.accion_registrar_parametros,
        )
        self.btn_registrar.pack()

        # 5. Historial

        self.btn_historial = tk.Button(
            self.content_area,
            text="Ver historial ▼",
            font=("Helvetica", 11, "bold"),
            bg=theme.COLOR.CAMPO,
            fg=theme.COLOR_TEXTO,
            cursor="hand2",
            padx=15,
            pady=4,
            command=self.alternar_historial_parametros,
        )
        self.btn_historial.pack(anchor="w", padx=20, pady=(25, 10))

        # Contenedor que se muestra/oculta (aún NO se hace pack aquí)
        self.frame_historial = tk.Frame(self.content_area, bg=theme.COLOR_TARJETA)

        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Treeview", background=theme.COLOR.CAMPO, fieldbackground=theme.COLOR.CAMPO,
                         foreground="white", rowheight=26, font=("Helvetica", 10))
        estilo.configure("Treeview.Heading", background="#1a1a1a", foreground="white",
                         font=(theme.FUENTE, 10, "bold"))

        columnas = ("punto", "empleado", "fecha", "hora",
                    "cloro", "ph", "dureza", "sst", "temp")
        encabezados = ["Punto de muestreo", "ID Empleado", "Fecha", "Hora",
                       "Cloro", "pH", "Dureza", "SST", "Temp"]

        # antes: self.content_area
        tabla_frame = tk.Frame(self.frame_historial, bg=theme.COLOR_TARJETA)
        tabla_frame.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        self.tabla_parametros = ttk.Treeview(
            tabla_frame, columns=columnas, show="headings", height=10)
        for col, texto in zip(columnas, encabezados):
            self.tabla_parametros.heading(col, text=texto)
            self.tabla_parametros.column(col, anchor="center", width=90)
        self.tabla_parametros.column("punto", width=180)

        scroll = ttk.Scrollbar(tabla_frame, orient="vertical",
                               command=self.tabla_parametros.yview)
        self.tabla_parametros.configure(yscrollcommand=scroll.set)
        self.tabla_parametros.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self.cargar_tabla_parametros()

        # antes: self.content_area
        frame_botones = tk.Frame(self.frame_historial, bg=theme.COLOR_TARJETA)
        frame_botones.pack(anchor="w", padx=20, pady=(0, 15))

        tk.Button(frame_botones, text="Editar seleccionado", bg="#1f5f8b", fg=theme.COLOR_TEXTO,
                  font=(theme.FUENTE, 10, "bold"),
                  command=self.iniciar_edicion).pack(side="left", padx=(0, 10))
        tk.Button(frame_botones, text="Eliminar seleccionado", bg="#8b0000", fg=theme.COLOR_TEXTO,
                  font=(theme.FUENTE, 10, "bold"),
                  command=self.eliminar_seleccionado).pack(side="left", padx=(0, 10))
        tk.Button(frame_botones, text="Cancelar edición", bg=theme.COLOR_CAMPO, fg=theme.COLOR_TEXTO,
                  font=("Helvetica", 10),
                  command=self.salir_edicion).pack(side="left")

        # funciones y cosillas

    def cargar_tabla_parametros(self):
        for fila in self.tabla_parametros.get_children():
            self.tabla_parametros.delete(fila)
        self.registros = {}

        for r in ParametrosModel.obtener_parametros():
            # r = (id_log, id_punto, punto, empleado, fecha, hora, cloro, ph, dureza, sst, temp)
            self.registros[str(r[0])] = r
            valores = []
            for v in r[2:]:
                if v is None:
                    valores.append("-")
                else:
                    valores.append(v)
            self.tabla_parametros.insert(
                "", "end", iid=str(r[0]), values=valores)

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

        if self.id_editando is None:
            exito = ParametrosModel.guardar_registro(
                self.id_employee, fecha_hora, punto_muestreo,
                cloro, ph, dureza_txt, sst, temp)
        else:
            exito = ParametrosModel.actualizar_registro(
                self.id_editando, fecha_hora, punto_muestreo,
                cloro, ph, dureza_txt, sst, temp)

        if exito:
            if self.id_editando is None:
                messagebox.showinfo("Registro Exitoso",
                                    "Parámetros registrados correctamente.")
            else:
                messagebox.showinfo("Registro Actualizado",
                                    "Los cambios se guardaron correctamente.")
                self.salir_edicion()
            self.cargar_tabla_parametros()
        else:
            messagebox.showerror("Error de Registro",
                                 "No se pudieron guardar los datos. Inténtalo de nuevo.")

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

    def iniciar_edicion(self):
        seleccion = self.tabla_parametros.selection()
        if not seleccion:
            messagebox.showwarning("Selecciona un registro",
                                   "Elige una fila de la tabla para editar.")
            return
        r = self.registros[seleccion[0]]
        self.id_editando = int(seleccion[0])

        self.entrada_fecha.set_date(datetime.strptime(r[4], "%d/%m/%Y"))
        hora, minuto = r[5].split(":")
        self.spin_hora.delete(0, "end")
        self.spin_hora.insert(0, hora)
        self.spin_min.delete(0, "end")
        self.spin_min.insert(0, minuto)

        self.combo_punto_muestreo.current(r[1] - 1)

        for e, valor in zip(self.entradas, r[6:]):
            e.delete(0, "end")
            if valor is not None:
                e.insert(0, valor)

        self.btn_registrar.config(text="Guardar cambios")

    def salir_edicion(self):
        self.id_editando = None
        self.btn_registrar.config(text="Registrar")
        for e in self.entradas:
            e.delete(0, "end")

    def eliminar_seleccionado(self):
        seleccion = self.tabla_parametros.selection()
        if not seleccion:
            messagebox.showwarning("Selecciona un registro",
                                   "Elige una fila de la tabla para eliminar.")
            return
        r = self.registros[seleccion[0]]
        confirmar = messagebox.askyesno(
            "Eliminar registro",
            f"¿Eliminar el registro de {r[2]} del {r[4]} a las {r[5]}?\n\nEsta acción no se puede deshacer.")
        if not confirmar:
            return
        if ParametrosModel.eliminar_registro(int(seleccion[0])):
            if self.id_editando == int(seleccion[0]):
                self.salir_edicion()
            self.cargar_tabla_parametros()
        else:
            messagebox.showerror("Error", "No se pudo eliminar el registro.")

    def alternar_historial_parametros(self):
        if self.historial_visible:
            self.frame_historial.pack_forget()
            self.btn_historial.config(text="Ver historial ▼")
        else:
            self.cargar_tabla_parametros()
            self.frame_historial.pack(fill="both", expand=True)
            self.btn_historial.config(text="Ocultar historial ▲")
        self.historial_visible = not self.historial_visible

    def iniciar_edicion_ingreso(self):
        seleccion = self.tree_ingresos.selection()
        if not seleccion or seleccion[0] not in self.ventas:
            messagebox.showwarning("Selecciona un registro",
                                   "Elige una fila de la tabla para editar.")
            return
        # (id_sell, id_employee, fecha, tipo, cantidad)
        v = self.ventas[seleccion[0]]
        self.id_sell_editando = v[0]

        self.entrada_fecha.set_date(datetime.strptime(str(v[2]), "%Y-%m-%d"))
        self.tipo_venta_var.set(v[3])
        self.entrada_cantidad.delete(0, tk.END)
        self.entrada_cantidad.insert(0, v[4])
        self.btn_registrar_ingreso.config(text="Guardar cambios")

    def salir_edicion_ingreso(self):
        self.id_sell_editando = None
        self.btn_registrar_ingreso.config(text="Registrar")
        self.entrada_cantidad.delete(0, tk.END)

    def eliminar_ingreso(self):
        seleccion = self.tree_ingresos.selection()
        if not seleccion or seleccion[0] not in self.ventas:
            messagebox.showwarning("Selecciona un registro",
                                   "Elige una fila de la tabla para eliminar.")
            return
        v = self.ventas[seleccion[0]]
        confirmar = messagebox.askyesno(
            "Eliminar venta",
            f"¿Eliminar la venta de {v[3]} del {v[2]} (cantidad: {v[4]})?\n\n"
            "Esta acción no se puede deshacer.")
        if not confirmar:
            return
        if IngresoModel.eliminar(v[0]):
            if self.id_sell_editando == v[0]:
                self.salir_edicion_ingreso()
            self.refresh_table_ingresos()
        else:
            messagebox.showerror("Error BD", "No se pudo eliminar la venta.")
