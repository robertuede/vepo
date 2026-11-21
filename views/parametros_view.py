from datetime import datetime
import re
import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from controllers.parametros_controller import ParametrosController


class ParametrosView(tk.Frame):
    def __init__(self, parent, id_employee, on_cerrar_sidebar=None):
        super().__init__(parent, bg="#2b2b2b")
        self.id_employee = id_employee
        self.on_cerrar_sidebar = on_cerrar_sidebar

        self.id_editando = None
        self.registros = {}
        self.historial_visible = False

        self._construir_ui()

    def _construir_ui(self):
        if self.on_cerrar_sidebar:
            self.bind("<Button-1>", lambda e: self.on_cerrar_sidebar())

        lbl_titulo = tk.Label(
            self,
            text="Registrar Parámetros",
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

        # 2. HORA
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
        vcmd_hora = (self.register(self.solo_hora), "%P")

        self.spin_hora = tk.Spinbox(
            caja_hora,
            from_=0,
            to=23,
            wrap=True,
            format="%02.0f",
            width=3,
            justify="center",
            font=("Helvetica", 11),
            bg="#3b3b3b",
            fg="white",
            insertbackground="white",
            buttonbackground="#3b3b3b",
            relief="flat",
            borderwidth=0,
            validate="key",
            validatecommand=vcmd_hora,
        )
        self.spin_hora.pack(side="left")

        tk.Label(
            caja_hora,
            text=":",
            font=("Helvetica", 11, "bold"),
            fg="white",
            bg="#3b3b3b",
        ).pack(side="left")

        self.spin_min = tk.Spinbox(
            caja_hora,
            from_=0,
            to=59,
            wrap=True,
            format="%02.0f",
            width=3,
            justify="center",
            font=("Helvetica", 11),
            bg="#3b3b3b",
            fg="white",
            insertbackground="white",
            buttonbackground="#3b3b3b",
            relief="flat",
            borderwidth=0,
            validate="key",
            validatecommand=vcmd_hora,
        )
        self.spin_min.pack(side="left")

        self.spin_hora.delete(0, "end")
        self.spin_hora.insert(0, ahora.strftime("%H"))
        self.spin_min.delete(0, "end")
        self.spin_min.insert(0, ahora.strftime("%M"))

        # 3. PUNTO DE MUESTREO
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
            values=[
                "Agua Cruda",
                "Filtro Carbon Activado",
                "Intercambiador",
                "Agua Purificada",
            ],
            font=("Helvetica", 11),
            width=22,
            state="readonly",
        )
        self.combo_punto_muestreo.pack(ipady=4)
        self.combo_punto_muestreo.current(0)

        # 4. REGISTRO DE PARÁMETROS
        frame_parametros = tk.Frame(form_frame, bg="#2b2b2b")
        frame_parametros.pack(side="left", padx=(0, 20), anchor="n")

        vcmd_decimal = (self.register(self.solo_decimal), "%P")
        etiquetas = [
            "Cloro (mg/L)",
            "pH",
            "Dureza (mg/L)",
            "SST (ppm)",
            "Temperatura (°C)",
        ]
        self.entradas = []
        for i in range(5):
            frame_parametros.grid_columnconfigure(i, uniform="param")

            tk.Label(
                frame_parametros,
                text=etiquetas[i],
                font=("Helvetica", 10, "bold"),
                fg="white",
                bg="#2b2b2b",
            ).grid(
                row=0,
                column=i,
                sticky="w",
                padx=(0 if i == 0 else 8, 8),
                pady=(0, 5),
            )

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
            e.grid(
                row=1,
                column=i,
                sticky="ew",
                padx=(0 if i == 0 else 8, 8),
                ipady=4,
            )
            self.entradas.append(e)

        self.e_cloro, self.e_ph, self.e_dureza, self.e_sst, self.e_temp = self.entradas

        # BOTÓN REGISTRAR
        frame_boton = tk.Frame(form_frame, bg="#2b2b2b")
        frame_boton.pack(side="left", anchor="s", pady=(22, 0))

        self.btn_registrar = tk.Button(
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
        self.btn_registrar.pack()

        # 5. HISTORIAL
        self.btn_historial = tk.Button(
            self,
            text="Ver historial ▼",
            font=("Helvetica", 11, "bold"),
            bg="#3b3b3b",
            fg="white",
            cursor="hand2",
            padx=15,
            pady=4,
            command=self.alternar_historial_parametros,
        )
        self.btn_historial.pack(anchor="w", padx=20, pady=(25, 10))

        self.frame_historial = tk.Frame(self, bg="#2b2b2b")

        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure(
            "Treeview",
            background="#3b3b3b",
            fieldbackground="#3b3b3b",
            foreground="white",
            rowheight=26,
            font=("Helvetica", 10),
        )
        estilo.configure(
            "Treeview.Heading",
            background="#1a1a1a",
            foreground="white",
            font=("Helvetica", 10, "bold"),
        )

        # Columnas alineadas con sampling_log y parameter_measurement:
        # (id_sampling_log, id_employee, id_measurement, chlorine, ph, hardness, sst, temperature)
        columnas = (
            "empleado",
            "medicion",
            "cloro",
            "ph",
            "dureza",
            "sst",
            "temp",
        )
        encabezados = [
            "ID Empleado",
            "ID Medición",
            "Cloro",
            "pH",
            "Dureza",
            "SST",
            "Temp",
        ]

        tabla_frame = tk.Frame(self.frame_historial, bg="#2b2b2b")
        tabla_frame.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        self.tabla_parametros = ttk.Treeview(
            tabla_frame, columns=columnas, show="headings", height=10
        )
        for col, texto in zip(columnas, encabezados):
            self.tabla_parametros.heading(col, text=texto)
            self.tabla_parametros.column(col, anchor="center", width=110)

        scroll = ttk.Scrollbar(
            tabla_frame, orient="vertical", command=self.tabla_parametros.yview
        )
        self.tabla_parametros.configure(yscrollcommand=scroll.set)
        self.tabla_parametros.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self.cargar_tabla_parametros()

        frame_botones = tk.Frame(self.frame_historial, bg="#2b2b2b")
        frame_botones.pack(anchor="w", padx=20, pady=(0, 15))

        tk.Button(
            frame_botones,
            text="Editar seleccionado",
            bg="#1f5f8b",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.iniciar_edicion,
        ).pack(side="left", padx=(0, 10))
        tk.Button(
            frame_botones,
            text="Eliminar seleccionado",
            bg="#8b0000",
            fg="white",
            font=("Helvetica", 10, "bold"),
            command=self.eliminar_seleccionado,
        ).pack(side="left", padx=(0, 10))
        tk.Button(
            frame_botones,
            text="Cancelar edición",
            bg="#3b3b3b",
            fg="white",
            font=("Helvetica", 10),
            command=self.salir_edicion,
        ).pack(side="left")

    def solo_hora(self, valor):
        if valor == "":
            return True
        return valor.isdigit() and len(valor) <= 2

    def solo_decimal(self, valor):
        if valor == "":
            return True
        return bool(re.fullmatch(r"-?\d*\.?\d*", valor))

    def _leer_numero_o_none(self, entry):
        texto = entry.get().strip().replace(",", ".")
        if texto == "":
            return None
        return float(texto)

    def alternar_historial_parametros(self):
        if self.historial_visible:
            self.frame_historial.pack_forget()
            self.btn_historial.config(text="Ver historial ▼")
            self.historial_visible = False
        else:
            self.frame_historial.pack(fill="both", expand=True)
            self.btn_historial.config(text="Ocultar historial ▲")
            self.historial_visible = True

    def cargar_tabla_parametros(self):
        for fila in self.tabla_parametros.get_children():
            self.tabla_parametros.delete(fila)
        self.registros = {}

        for r in ParametrosController.listar_parametros():
            id_log = r[0]
            self.registros[str(id_log)] = r
            valores = ["-" if v is None else v for v in r[1:]]
            self.tabla_parametros.insert("", "end", iid=str(id_log), values=valores)

    def accion_registrar_parametros(self):
        punto_nombre = self.combo_punto_muestreo.get()

        try:
            cloro = self._leer_numero_o_none(self.e_cloro)
            ph = self._leer_numero_o_none(self.e_ph)
            dureza = self._leer_numero_o_none(self.e_dureza)
            sst = self._leer_numero_o_none(self.e_sst)
            temp = self._leer_numero_o_none(self.e_temp)
        except ValueError:
            messagebox.showerror(
                "Error de Validación",
                "Revisa los parámetros: deben ser números válidos.",
            )
            return

        avisos = ParametrosController.revisar_normas(
            cloro, ph, dureza, sst, punto_nombre=punto_nombre
        )
        if avisos:
            seguir = messagebox.askyesno(
                "Fuera de norma (NOM-127)",
                "\n".join(avisos) + "\n\n¿Guardar de todos modos?",
            )
            if not seguir:
                return

        if self.id_editando is None:
            exito, mensaje = ParametrosController.registrar_parametros(
                self.id_employee, cloro, ph, dureza, sst, temp
            )
            titulo_error = "Error al registrar"
        else:
            exito, mensaje = ParametrosController.editar_parametros(
                self.id_editando, cloro, ph, dureza, sst, temp
            )
            titulo_error = "Error al actualizar"

        if exito:
            self.salir_edicion()
            self.cargar_tabla_parametros()
        else:
            messagebox.showerror(titulo_error, mensaje)

    def iniciar_edicion(self):
        seleccion = self.tabla_parametros.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un registro para editar.")
            return

        iid = seleccion[0]
        if iid not in self.registros:
            return

        r = self.registros[iid]
        self.id_editando = r[0]

        campos = [self.e_cloro, self.e_ph, self.e_dureza, self.e_sst, self.e_temp]
        for entrada, val in zip(campos, r[3:8]):
            entrada.delete(0, tk.END)
            if val is not None:
                entrada.insert(0, str(val))

        self.btn_registrar.config(text="Actualizar")

    def eliminar_seleccionado(self):
        seleccion = self.tabla_parametros.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un registro para eliminar.")
            return

        iid = seleccion[0]
        if messagebox.askyesno("Confirmar", "¿Deseas eliminar el registro seleccionado?"):
            exito, mensaje = ParametrosController.eliminar_parametros(int(iid))
            if exito:
                if self.id_editando == int(iid):
                    self.salir_edicion()
                self.cargar_tabla_parametros()
            else:
                messagebox.showerror("Error BD", mensaje)

    def salir_edicion(self):
        self.id_editando = None
        for e in self.entradas:
            e.delete(0, tk.END)
        self.btn_registrar.config(text="Registrar")