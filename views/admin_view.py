import re
import tkinter as tk
from tkinter import ttk
from views.dialogo import avisar
from datetime import date
from styles import theme
from views.selector_fecha import SelectorFecha
import customtkinter as ctk
from views.ventana import estilizar_ventana
from models.admin_model import AdminModel, ROLES, ESTATUS


class AdminView(ctk.CTkToplevel):
    def __init__(self, home, id_employee):
        super().__init__(home, fg_color=theme.COLOR_FONDO)
        self.home = home
        self.id_employee = id_employee

        self.title("Administrar Usuarios - VEPO")
        estilizar_ventana(self)
        self.geometry("1280x720")
        self.after(50, lambda: self.state("zoomed"))
        self.protocol("WM_DELETE_WINDOW", self.regresar)

        self.id_usuario_editando = None
        self.usuarios = {}
        self.campos_admin = {}

        self.construir_barra()
        self.content_area = ctk.CTkFrame(
            self, corner_radius=0, fg_color=theme.COLOR_FONDO
        )
        self.content_area.pack(fill="both", expand=True)
        self.construir_vista()
        

    # ---------- navegación ----------
    def regresar(self):
        self.home.deiconify()
        self.home.after(50, lambda: self.home.state("zoomed"))
        self.destroy()

    def construir_barra(self):
        barra = ctk.CTkFrame(
            self, height=56, corner_radius=0, fg_color=theme.COLOR_FONDO
        )
        barra.pack(fill="x")
        barra.pack_propagate(False)

        ctk.CTkFrame(
            self, height=1, corner_radius=0, fg_color=theme.COLOR_BORDE_SUAVE
        ).pack(fill="x")

        ctk.CTkButton(
            barra, text="← Regresar", width=120, height=36, corner_radius=8,
            font=ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold"),
            fg_color="transparent", text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            border_width=2, border_color=theme.COLOR_BORDE_SUAVE,
            command=self.regresar,
        ).pack(side="left", padx=(15, 10), pady=8)

        ctk.CTkLabel(
            barra, text="VEPO",
            font=ctk.CTkFont(family=theme.FUENTE, size=22, weight="bold"),
            text_color=theme.COLOR_TEXTO,
        ).pack(side="left", padx=10)

    # ---------- vista ----------
    def construir_vista(self):
        self.fuente_label = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")
        self.fuente_texto = ctk.CTkFont(family=theme.FUENTE, size=14)

        ctk.CTkLabel(
            self.content_area, text="Administrar Usuarios",
            font=ctk.CTkFont(family=theme.FUENTE, size=24, weight="bold"),
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", padx=30, pady=(20, 5))

        form = ctk.CTkFrame(self.content_area, fg_color="transparent")
        form.pack(anchor="w", padx=30, pady=5)

        # Datos personales
        datos = self.crear_seccion(form, "DATOS PERSONALES")
        self.crear_campo(datos, "Primer nombre", 0, 0, "name", solo_letras=True)
        self.crear_campo(datos, "Segundo nombre", 0, 1, "name2", solo_letras=True)
        self.crear_campo(datos, "Apellido paterno", 0, 2, "lastname", solo_letras=True)
        self.crear_campo(datos, "Apellido materno", 0, 3, "lastname2", solo_letras=True)

        ctk.CTkLabel(
            datos, text="Fecha de nacimiento", font=self.fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).grid(row=0, column=4, sticky="w", padx=(0, 15), pady=(6, 2))

        self.entrada_nacimiento = SelectorFecha(datos, alto=34)
        self.entrada_nacimiento.grid(row=1, column=4, sticky="w", padx=(0, 15))

                # Domicilio y Contacto, lado a lado
        fila_dc = ctk.CTkFrame(form, fg_color="transparent")
        fila_dc.pack(anchor="w")

        col_dom = ctk.CTkFrame(fila_dc, fg_color="transparent")
        col_dom.pack(side="left", anchor="n", padx=(0, 40))
        col_con = ctk.CTkFrame(fila_dc, fg_color="transparent")
        col_con.pack(side="left", anchor="n")

        domicilio = self.crear_seccion(col_dom, "DOMICILIO")
        contacto = self.crear_seccion(col_con, "CONTACTO")

        # Domicilio
        self.crear_campo(domicilio, "Calle", 0, 0, "street")
        self.crear_campo(domicilio, "Núm. exterior", 0, 1, "ext_number", ancho=10)
        self.crear_campo(domicilio, "Núm. interior", 0, 2, "int_number", ancho=10)
        self.crear_campo(domicilio, "Código postal", 0, 3, "zip", ancho=10, numerico=True)

        # Contacto
        self.crear_campo(contacto, "Correo", 0, 0, "email")
        self.crear_campo(contacto, "Celular (10 dígitos)", 0, 1, "cellphone", numerico=True)
        self.crear_campo(contacto, "Teléfono", 0, 2, "telephone", numerico=True)

        # Acceso
        acceso = self.crear_seccion(form, "ACCESO AL SISTEMA")
        self.crear_campo(acceso, "Usuario", 0, 0, "username")
        self.crear_campo(acceso, "Contraseña", 0, 1, "password", show="*")

        estilo_combo = dict(
            width=180, height=34, corner_radius=8, state="readonly",
            font=self.fuente_texto, dropdown_font=self.fuente_texto,
            fg_color=theme.COLOR_CAMPO, text_color=theme.COLOR_TEXTO,
            border_color=theme.COLOR_BORDE_SUAVE, border_width=2,
            button_color=theme.COLOR_BORDE_SUAVE,
            button_hover_color=theme.COLOR_BOTON_HOVER,
            dropdown_fg_color=theme.COLOR_CAMPO,
            dropdown_text_color=theme.COLOR_TEXTO,
            dropdown_hover_color=theme.COLOR_HOVER_SUAVE,
        )

        ctk.CTkLabel(
            acceso, text="Rol", font=self.fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).grid(row=0, column=2, sticky="w", padx=(0, 15), pady=(6, 2))
        self.combo_rol = ctk.CTkComboBox(
            acceso, values=list(ROLES.keys()), **estilo_combo
        )
        self.combo_rol.grid(row=1, column=2, sticky="w", padx=(0, 15))
        self.combo_rol.set(list(ROLES.keys())[0])

        ctk.CTkLabel(
            acceso, text="Estatus", font=self.fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).grid(row=0, column=3, sticky="w", padx=(0, 15), pady=(6, 2))
        self.combo_estatus = ctk.CTkComboBox(
            acceso, values=list(ESTATUS.keys()), **estilo_combo
        )
        self.combo_estatus.grid(row=1, column=3, sticky="w", padx=(0, 15))
        self.combo_estatus.set(list(ESTATUS.keys())[0])

        self.lbl_pass_hint = ctk.CTkLabel(
            acceso, text="",
            font=ctk.CTkFont(family=theme.FUENTE, size=12, slant="italic"),
            text_color=theme.COLOR_TEXTO_SUAVE,
        )
        self.lbl_pass_hint.grid(row=2, column=1, sticky="w")
        # Botones
        
        frame_botones = ctk.CTkFrame(self.content_area, fg_color="transparent")
        frame_botones.pack(anchor="w", padx=30, pady=(15, 5))

        self.btn_guardar_usuario = ctk.CTkButton(
            frame_botones, text="Registrar usuario", height=38,
            corner_radius=10, font=self.fuente_label,
            fg_color=theme.COLOR_BOTON, hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.accion_guardar_usuario,
        )
        self.btn_guardar_usuario.pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            frame_botones, text="Editar seleccionado", height=38,
            corner_radius=10, font=self.fuente_label,
            fg_color=theme.COLOR_BOTON, hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.iniciar_edicion_usuario,
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            frame_botones, text="Cancelar / Limpiar", height=38,
            corner_radius=10, font=self.fuente_texto, fg_color="transparent",
            text_color=theme.COLOR_TEXTO, hover_color=theme.COLOR_HOVER_SUAVE,
            border_width=2, border_color=theme.COLOR_BORDE_SUAVE,
            command=self.salir_edicion_usuario,
        ).pack(side="left")

        # Tabla
        
        ctk.CTkLabel(
            self.content_area, text="Usuarios Registrados (Base de Datos)",
            font=ctk.CTkFont(family=theme.FUENTE, size=18, weight="bold"),
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", padx=30, pady=(15, 5))

        tabla_frame = ctk.CTkFrame(
            self.content_area, corner_radius=10,
            fg_color=theme.COLOR_CAMPO,
            border_width=1, border_color=theme.COLOR_BORDE_SUAVE,
        )
        tabla_frame.pack(fill="both", expand=True, padx=30, pady=(0, 15))

        escala = self.content_area._get_widget_scaling()

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=theme.COLOR_CAMPO,
            fieldbackground=theme.COLOR_CAMPO,
            foreground=theme.COLOR_TEXTO,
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
            foreground=[("selected", theme.COLOR_TEXTO_BOTON)],
        )
        style.map("Treeview.Heading", background=[("active", theme.COLOR_HOVER_SUAVE)])

        columnas = ("id", "usuario", "nombre", "rol", "estatus", "correo", "celular")
        encabezados = ["ID", "Usuario", "Nombre completo", "Rol", "Estatus", "Correo", "Celular"]
        self.tree_usuarios = ttk.Treeview(
            tabla_frame, columns=columnas, show="headings", height=7
        )
        for col, texto in zip(columnas, encabezados):
            self.tree_usuarios.heading(col, text=texto)
            self.tree_usuarios.column(col, anchor="center", width=int(100 * escala))
        self.tree_usuarios.column("id", width=int(50 * escala))
        self.tree_usuarios.column("nombre", width=int(250 * escala))
        self.tree_usuarios.column("correo", width=int(200 * escala))

        scroll = ctk.CTkScrollbar(
            tabla_frame, orientation="vertical",
            command=self.tree_usuarios.yview,
            fg_color=theme.COLOR_CAMPO,
            button_color=theme.COLOR_BORDE_SUAVE,
            button_hover_color=theme.COLOR_BOTON_HOVER,
        )
        self.tree_usuarios.configure(yscroll=scroll.set)
        self.tree_usuarios.pack(side="left", fill="both", expand=True, padx=6, pady=6)
        scroll.pack(side="right", fill="y", padx=(0, 4), pady=6)

        self.cargar_tabla_usuarios()

    # ---------- utilidades ----------
    def solo_digitos(self, texto):
        return texto == "" or (texto.isascii() and texto.isdigit() and len(texto) <= 15)
    
    def solo_letras(self, texto):
        # Permite borrar todo o escribir solo letras y espacios
        if texto == "":
            return True
        return all(c.isalpha() or c.isspace() for c in texto)
    
    def crear_campo(self, padre, texto, fila, col, clave,
                    ancho=18, show="", numerico=False, solo_letras=False):
        ctk.CTkLabel(
            padre, text=texto, font=self.fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).grid(row=fila, column=col, sticky="w", padx=(0, 15), pady=(6, 2))

        opciones = {}
        if numerico:
            opciones["validate"] = "key"
            opciones["validatecommand"] = (self.register(self.solo_digitos), "%P")
        elif solo_letras:
            opciones["validate"] = "key"
            opciones["validatecommand"] = (self.register(self.solo_letras), "%P")

        e = ctk.CTkEntry(
            padre, width=ancho * 10, height=34, corner_radius=8,
            font=self.fuente_texto, fg_color=theme.COLOR_CAMPO,
            text_color=theme.COLOR_TEXTO,
            border_color=theme.COLOR_BORDE_SUAVE,
            show=show, **opciones,
        )
        e.grid(row=fila + 1, column=col, sticky="w", padx=(0, 15))
        self.campos_admin[clave] = e

    def crear_seccion(self, padre, titulo):
        ctk.CTkLabel(
            padre, text=titulo,
            font=ctk.CTkFont(family=theme.FUENTE, size=12, weight="bold"),
            text_color=theme.COLOR_TEXTO_SUAVE,
        ).pack(anchor="w", pady=(10, 0))

        marco = ctk.CTkFrame(padre, fg_color="transparent")
        marco.pack(anchor="w")
        return marco

    def poner_texto(self, entrada, valor):
        entrada.configure(state="normal", fg_color=theme.COLOR_CAMPO)
        entrada.delete(0, tk.END)
        if valor is not None:
            entrada.insert(0, valor)

    # ---------- tabla ----------
    def cargar_tabla_usuarios(self):
        for fila in self.tree_usuarios.get_children():
            self.tree_usuarios.delete(fila)
        self.usuarios = {}
        roles_inv = {v: k for k, v in ROLES.items()}
        estatus_inv = {v: k for k, v in ESTATUS.items()}

        for r in AdminModel.obtener_usuarios():
            self.usuarios[str(r[0])] = r
            nombre = " ".join(p for p in (r[2], r[3], r[4], r[5]) if p)
            self.tree_usuarios.insert(
                "", "end", iid=str(r[0]),
                values=(r[0], r[1] or "-", nombre,
                        roles_inv.get(r[14], "-"), estatus_inv.get(r[15], "-"),
                        r[11] or "-", r[12] or "-"))

    # ---------- editar ----------
    def iniciar_edicion_usuario(self):
        seleccion = self.tree_usuarios.selection()
        if not seleccion:
            avisar(self,"Selecciona un usuario",
                                   "Elige una fila de la tabla para editar.")
            return
        r = self.usuarios[seleccion[0]]
        self.id_usuario_editando = r[0]
        c = self.campos_admin

        mapa = {"username": r[1], "name": r[2], "name2": r[3], "lastname": r[4],
                "lastname2": r[5], "street": r[7], "zip": r[8], "int_number": r[9],
                "ext_number": r[10], "email": r[11], "cellphone": r[12],
                "telephone": r[13]}
        for clave, valor in mapa.items():
            self.poner_texto(c[clave], valor)
        self.poner_texto(c["password"], None)
        c["username"].configure(state="readonly", fg_color=theme.COLOR_TARJETA)

        if r[6] is not None:
            self.entrada_nacimiento.set_date(r[6])

        roles_inv = {v: k for k, v in ROLES.items()}
        estatus_inv = {v: k for k, v in ESTATUS.items()}
        self.combo_rol.set(roles_inv.get(r[14], "Empleado"))
        self.combo_estatus.set(estatus_inv.get(r[15], "Activo"))

        self.lbl_pass_hint.configure(text="Déjala vacía para no cambiarla")
        self.btn_guardar_usuario.configure(text="Guardar cambios")

    def salir_edicion_usuario(self):
        self.id_usuario_editando = None
        for e in self.campos_admin.values():
            self.poner_texto(e, None)
        self.entrada_nacimiento.set_date(date.today())
        self.combo_rol.set(list(ROLES.keys())[0])
        self.combo_estatus.set(list(ESTATUS.keys())[0])
        self.lbl_pass_hint.configure(text="")
        self.btn_guardar_usuario.configure(text="Registrar usuario")

    # ---------- guardar ----------
    def accion_guardar_usuario(self):
        c = self.campos_admin
        d = {}
        for clave in ["name", "name2", "lastname", "lastname2", "street", "zip",
                      "int_number", "ext_number", "email", "cellphone", "telephone"]:
            texto = c[clave].get().strip()
            d[clave] = texto if texto != "" else None
        d["username"] = c["username"].get().strip()
        password = c["password"].get()

        # Validaciones
        if d["name"] is None or d["lastname"] is None:
            avisar(self, "Error de Validación",
                    "El primer nombre y el apellido paterno son obligatorios.",tipo="error")
            return
        if d["username"] == "":
            avisar(self, "Error de Validación", "Captura el usuario.", tipo="error")
            return
        if self.id_usuario_editando is None and password == "":
            avisar(self, "Error de Validación", "Captura la contraseña.", tipo="error")
            return

        nacimiento = self.entrada_nacimiento.get_date()
        if nacimiento >= date.today():
            avisar(self,"Error de Validación",
                     "Captura una fecha de nacimiento válida.", tipo="error")
            return
        if d["email"] is not None and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", d["email"]):
            avisar(self, "Error de Validación", "El correo no es válido.", tipo="error")
            return
        if d["cellphone"] is not None and len(d["cellphone"]) != 10:
            avisar(self, "Error de Validación", "El celular debe tener 10 dígitos.", tipo="error")
            return
        if d["zip"] is not None and len(d["zip"]) != 5:
            avisar(self,"Error de Validación", "El código postal debe tener 5 dígitos.", tipo="error")
            return

        d["birthdate"] = nacimiento
        d["id_rol"] = ROLES[self.combo_rol.get()]
        d["id_status"] = ESTATUS[self.combo_estatus.get()]

        if self.id_usuario_editando is None:
            if AdminModel.username_existe(d["username"]):
                avisar(self,"Error de Validación", "Ese usuario ya existe.", tipo="error")
                return
            d["password"] = AdminModel.preparar_password(password)
            exito = AdminModel.crear_usuario(d)
        else:
            # Evita que el admin se bloquee a sí mismo
            if (self.id_usuario_editando == self.id_employee and
                    (d["id_status"] != ESTATUS["Activo"] or d["id_rol"] != ROLES["Administrador"])):
                avisar(self, "Acción no permitida",
                         "No puedes desactivarte ni quitarte el rol de administrador a ti mismo.", tipo="error")
                return
            if password != "":
                d["password"] = AdminModel.preparar_password(password)
            else:
                d["password"] = None
            exito = AdminModel.actualizar_usuario(self.id_usuario_editando, d)

        if exito:
            if self.id_usuario_editando is None:
                avisar(self, "Registro Exitoso", "Usuario registrado correctamente.")
            else:
                avisar(self,"Registro Actualizado", "Los cambios se guardaron correctamente.")
            self.salir_edicion_usuario()
            self.cargar_tabla_usuarios()
        else:
            avisar(self, "Error BD",
                         "No se pudo guardar el usuario. Revisa la consola.", tipo="error")


