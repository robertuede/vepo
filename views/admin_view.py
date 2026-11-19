import re
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from tkcalendar import DateEntry
from models.admin_model import AdminModel, ROLES, ESTATUS


class AdminView(tk.Toplevel):
    def __init__(self, home, id_employee):
        super().__init__(home)
        self.home = home
        self.id_employee = id_employee

        self.title("Administrar Usuarios - VEPO")
        self.geometry(home.geometry())      # misma posición y tamaño que el home
        self.configure(bg="#2b2b2b")
        # Si cierran con la X, también regresa al home (para no dejar la app oculta)
        self.protocol("WM_DELETE_WINDOW", self.regresar)

        self.id_usuario_editando = None
        self.usuarios = {}
        self.campos_admin = {}

        self.construir_barra()
        self.content_area = tk.Frame(self, bg="#2b2b2b")
        self.content_area.pack(fill="both", expand=True)
        self.construir_vista()

    # ---------- navegación ----------
    def regresar(self):
        self.home.deiconify()
        self.destroy()

    def construir_barra(self):
        barra = tk.Frame(self, bg="#1a1a1a", height=50)
        barra.pack(fill="x")
        barra.pack_propagate(False)

        tk.Button(
            barra, text="← Regresar", font=("Helvetica", 11, "bold"),
            bg="#3b3b3b", fg="white", cursor="hand2", padx=12,
            command=self.regresar,
        ).pack(side="left", padx=15, pady=8)

        tk.Label(
            barra, text="vepo", font=("Helvetica", 14, "bold"),
            fg="white", bg="#1a1a1a",
        ).pack(side="left", padx=10)

    # ---------- vista ----------
    def construir_vista(self):
        tk.Label(
            self.content_area, text="Administrar Usuarios",
            font=("Helvetica", 14, "bold"), fg="white", bg="#2b2b2b",
        ).pack(anchor="w", padx=20, pady=(15, 10))

        form = tk.Frame(self.content_area, bg="#2b2b2b")
        form.pack(anchor="w", padx=20, pady=5)

        # Datos personales
        self.crear_campo(form, "Primer nombre", 0, 0, "name", solo_letras=True)
        self.crear_campo(form, "Segundo nombre", 0, 1, "name2", solo_letras=True)
        self.crear_campo(form, "Apellido paterno", 0, 2, "lastname", solo_letras=True)
        self.crear_campo(form, "Apellido materno", 0, 3, "lastname2", solo_letras=True)

        tk.Label(form, text="Fecha de nacimiento", font=("Helvetica", 10, "bold"),
                 fg="white", bg="#2b2b2b").grid(row=0, column=4, sticky="w",
                                                padx=(0, 15), pady=(8, 3))
        self.entrada_nacimiento = DateEntry(
            form, font=("Helvetica", 11), width=15, bg="#3b3b3b", fg="white",
            date_pattern="dd/mm/yyyy", maxdate=date.today(),
            borderwidth=1, relief="solid")
        self.entrada_nacimiento.grid(row=1, column=4, sticky="w", padx=(0, 15), ipady=4)

        # Domicilio
        self.crear_campo(form, "Calle", 2, 0, "street")
        self.crear_campo(form, "Núm. exterior", 2, 1, "ext_number", ancho=10)
        self.crear_campo(form, "Núm. interior", 2, 2, "int_number", ancho=10)
        self.crear_campo(form, "Código postal", 2, 3, "zip", ancho=10, numerico=True)

        # Contacto
        self.crear_campo(form, "Correo", 4, 0, "email")
        self.crear_campo(form, "Celular (10 dígitos)", 4, 1, "cellphone", numerico=True)
        self.crear_campo(form, "Teléfono", 4, 2, "telephone", numerico=True)

        # Acceso
        self.crear_campo(form, "Usuario", 6, 0, "username")
        self.crear_campo(form, "Contraseña", 6, 1, "password", show="*")

        tk.Label(form, text="Rol", font=("Helvetica", 10, "bold"),
                 fg="white", bg="#2b2b2b").grid(row=6, column=2, sticky="w",
                                                padx=(0, 15), pady=(8, 3))
        self.combo_rol = ttk.Combobox(form, values=list(ROLES.keys()),
                                      font=("Helvetica", 11), width=15, state="readonly")
        self.combo_rol.grid(row=7, column=2, sticky="w", padx=(0, 15), ipady=4)
        self.combo_rol.current(0)

        tk.Label(form, text="Estatus", font=("Helvetica", 10, "bold"),
                 fg="white", bg="#2b2b2b").grid(row=6, column=3, sticky="w",
                                                padx=(0, 15), pady=(8, 3))
        self.combo_estatus = ttk.Combobox(form, values=list(ESTATUS.keys()),
                                          font=("Helvetica", 11), width=15, state="readonly")
        self.combo_estatus.grid(row=7, column=3, sticky="w", padx=(0, 15), ipady=4)
        self.combo_estatus.current(0)

        self.lbl_pass_hint = tk.Label(form, text="", font=("Helvetica", 9, "italic"),
                                      fg="#aaaaaa", bg="#2b2b2b")
        self.lbl_pass_hint.grid(row=8, column=1, sticky="w")

        # Botones
        frame_botones = tk.Frame(self.content_area, bg="#2b2b2b")
        frame_botones.pack(anchor="w", padx=20, pady=(10, 5))

        self.btn_guardar_usuario = tk.Button(
            frame_botones, text="Registrar usuario", bg="#245f8a", fg="white",
            font=("Helvetica", 11, "bold"), cursor="hand2", padx=15, pady=4,
            command=self.accion_guardar_usuario)
        self.btn_guardar_usuario.pack(side="left", padx=(0, 10))

        tk.Button(frame_botones, text="Editar seleccionado", bg="#1f5f8b", fg="white",
                  font=("Helvetica", 10, "bold"), cursor="hand2",
                  command=self.iniciar_edicion_usuario).pack(side="left", padx=(0, 10))
        tk.Button(frame_botones, text="Cancelar / Limpiar", bg="#3b3b3b", fg="white",
                  font=("Helvetica", 10), cursor="hand2",
                  command=self.salir_edicion_usuario).pack(side="left")

        # Tabla
        tk.Label(self.content_area, text="Usuarios Registrados (Base de Datos)",
                 font=("Helvetica", 12, "bold"), fg="white", bg="#2b2b2b"
                 ).pack(anchor="w", padx=20, pady=(15, 5))

        tabla_frame = tk.Frame(self.content_area, bg="#2b2b2b")
        tabla_frame.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#3b3b3b", foreground="white",
                        fieldbackground="#3b3b3b", rowheight=25)
        style.configure("Treeview.Heading", background="#1e1e1e", foreground="white",
                        font=("Helvetica", 10, "bold"))
        style.map("Treeview", background=[("selected", "#245f8a")])

        columnas = ("id", "usuario", "nombre", "rol", "estatus", "correo", "celular")
        encabezados = ["ID", "Usuario", "Nombre completo", "Rol", "Estatus", "Correo", "Celular"]
        self.tree_usuarios = ttk.Treeview(tabla_frame, columns=columnas,
                                          show="headings", height=8)
        for col, texto in zip(columnas, encabezados):
            self.tree_usuarios.heading(col, text=texto)
            self.tree_usuarios.column(col, anchor="center", width=100)
        self.tree_usuarios.column("id", width=50)
        self.tree_usuarios.column("nombre", width=250)
        self.tree_usuarios.column("correo", width=200)

        scroll = ttk.Scrollbar(tabla_frame, orient="vertical",
                               command=self.tree_usuarios.yview)
        self.tree_usuarios.configure(yscroll=scroll.set)
        self.tree_usuarios.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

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
            tk.Label(padre, text=texto, font=("Helvetica", 10, "bold"),
                    fg="white", bg="#2b2b2b").grid(row=fila, column=col, sticky="w",
                                                    padx=(0, 15), pady=(8, 3))
            opciones = {}
            if numerico:
                opciones["validate"] = "key"
                opciones["validatecommand"] = (self.register(self.solo_digitos), "%P")
            elif solo_letras:
                opciones["validate"] = "key"
                opciones["validatecommand"] = (self.register(self.solo_letras), "%P")

            e = tk.Entry(padre, font=("Helvetica", 11), width=ancho, bg="#3b3b3b",
                        fg="white", insertbackground="white", borderwidth=1,
                        relief="solid", show=show, **opciones)
            e.grid(row=fila + 1, column=col, sticky="w", padx=(0, 15), ipady=4)
            self.campos_admin[clave] = e

    def poner_texto(self, entrada, valor):
        entrada.config(state="normal")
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
            messagebox.showwarning("Selecciona un usuario",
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
        c["username"].config(state="readonly", readonlybackground="#555555")

        if r[6] is not None:
            self.entrada_nacimiento.set_date(r[6])

        roles_inv = {v: k for k, v in ROLES.items()}
        estatus_inv = {v: k for k, v in ESTATUS.items()}
        self.combo_rol.set(roles_inv.get(r[14], "Empleado"))
        self.combo_estatus.set(estatus_inv.get(r[15], "Activo"))

        self.lbl_pass_hint.config(text="Déjala vacía para no cambiarla")
        self.btn_guardar_usuario.config(text="Guardar cambios")

    def salir_edicion_usuario(self):
        self.id_usuario_editando = None
        for e in self.campos_admin.values():
            self.poner_texto(e, None)
        self.entrada_nacimiento.set_date(date.today())
        self.combo_rol.current(0)
        self.combo_estatus.current(0)
        self.lbl_pass_hint.config(text="")
        self.btn_guardar_usuario.config(text="Registrar usuario")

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
            messagebox.showerror("Error de Validación",
                                 "El primer nombre y el apellido paterno son obligatorios.")
            return
        if d["username"] == "":
            messagebox.showerror("Error de Validación", "Captura el usuario.")
            return
        if self.id_usuario_editando is None and password == "":
            messagebox.showerror("Error de Validación", "Captura la contraseña.")
            return

        nacimiento = self.entrada_nacimiento.get_date()
        if nacimiento >= date.today():
            messagebox.showerror("Error de Validación",
                                 "Captura una fecha de nacimiento válida.")
            return
        if d["email"] is not None and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", d["email"]):
            messagebox.showerror("Error de Validación", "El correo no es válido.")
            return
        if d["cellphone"] is not None and len(d["cellphone"]) != 10:
            messagebox.showerror("Error de Validación", "El celular debe tener 10 dígitos.")
            return
        if d["zip"] is not None and len(d["zip"]) != 5:
            messagebox.showerror("Error de Validación", "El código postal debe tener 5 dígitos.")
            return

        d["birthdate"] = nacimiento
        d["id_rol"] = ROLES[self.combo_rol.get()]
        d["id_status"] = ESTATUS[self.combo_estatus.get()]

        if self.id_usuario_editando is None:
            if AdminModel.username_existe(d["username"]):
                messagebox.showerror("Error de Validación", "Ese usuario ya existe.")
                return
            d["password"] = AdminModel.preparar_password(password)
            exito = AdminModel.crear_usuario(d)
        else:
            # Evita que el admin se bloquee a sí mismo
            if (self.id_usuario_editando == self.id_employee and
                    (d["id_status"] != ESTATUS["Activo"] or d["id_rol"] != ROLES["Administrador"])):
                messagebox.showerror("Acción no permitida",
                                     "No puedes desactivarte ni quitarte el rol de administrador a ti mismo.")
                return
            if password != "":
                d["password"] = AdminModel.preparar_password(password)
            else:
                d["password"] = None
            exito = AdminModel.actualizar_usuario(self.id_usuario_editando, d)

        if exito:
            if self.id_usuario_editando is None:
                messagebox.showinfo("Registro Exitoso", "Usuario registrado correctamente.")
            else:
                messagebox.showinfo("Registro Actualizado", "Los cambios se guardaron correctamente.")
            self.salir_edicion_usuario()
            self.cargar_tabla_usuarios()
        else:
            messagebox.showerror("Error BD",
                                 "No se pudo guardar el usuario. Revisa la consola.")


