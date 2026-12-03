from datetime import datetime
import re
import tkinter as tk
from tkinter import ttk
import customtkinter as ctk
from styles import theme
from views.selector_fecha import SelectorFecha
from views.dialogo import confirmar, avisar
from controllers.parametros_controller import ParametrosController


class ParametrosView(ctk.CTkFrame):
    def __init__(self, parent, id_employee, on_cerrar_sidebar=None):
        super().__init__(parent, fg_color=theme.COLOR_FONDO,corner_radius=0)
        self.id_employee = id_employee
        self.on_cerrar_sidebar = on_cerrar_sidebar

        self.id_editando = None
        self.registros = {}
        self.historial_visible = False

        self._construir_ui()

    def _construir_ui(self):
        if self.on_cerrar_sidebar:
            self.bind("<Button-1>", lambda e: self.on_cerrar_sidebar())

        fuente_titulo = ctk.CTkFont(family=theme.FUENTE, size=24, weight="bold")
        fuente_label = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")
        fuente_texto = ctk.CTkFont(family=theme.FUENTE, size=14,)
            

        ctk.CTkLabel(
            self,
            text="Registrar Parámetros",
            font=fuente_titulo,
            text_color=theme.COLOR_TEXTO
        ).pack(anchor="w", padx=20, pady=(15, 10))

        form_frame = ctk.CTkFrame(self, fg_color="transparent")
        form_frame.pack(anchor="w", padx=20, pady=5)

        fila_params = ctk.CTkFrame(self, fg_color="transparent")
        fila_params.pack(anchor="w", padx=30, pady=(10, 5))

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


        # 2. HORA
        frame_hora = ctk.CTkFrame(form_frame, fg_color="transparent")
        frame_hora.pack(side="left", padx=(0, 25), anchor="n")

        ctk.CTkLabel(
            frame_hora, text="Hora (HH:MM)", font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", pady=(0, 5))

        ahora = datetime.now()
        vcmd_hora = (self.register(self.solo_hora), "%P")

        caja_hora = ctk.CTkFrame(
            frame_hora, corner_radius=8, fg_color=theme.COLOR_CAMPO,
            border_width=2, border_color=theme.COLOR_BORDE_SUAVE,
        )
        caja_hora.pack()

        estilo_hora = dict(
            width=52, height=36, border_width=0, corner_radius=6,
            justify="center", font=fuente_texto,
            fg_color=theme.COLOR_CAMPO, text_color=theme.COLOR_TEXTO,
            validate="key", validatecommand=vcmd_hora,
        )
        self.spin_hora = ctk.CTkEntry(caja_hora, **estilo_hora)
        self.spin_hora.pack(side="left", padx=(6, 0), pady=2)

        ctk.CTkLabel(
            caja_hora, text=":", font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(side="left")

        self.spin_min = ctk.CTkEntry(caja_hora, **estilo_hora)
        self.spin_min.pack(side="left", padx=(0, 6), pady=2)

        self.spin_hora.insert(0, ahora.strftime("%H"))
        self.spin_min.insert(0, ahora.strftime("%M"))

        # 3. PUNTO DE MUESTREO
        frame_punto_muestreo = ctk.CTkFrame(form_frame, fg_color="transparent")
        frame_punto_muestreo.pack(side="left", anchor="n")

        ctk.CTkLabel(
            frame_punto_muestreo, text="Punto de muestreo", font=fuente_label,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", pady=(0, 5))

        self.combo_punto_muestreo = ctk.CTkComboBox(
            frame_punto_muestreo,
            values=[
                "Agua Cruda",
                "Filtro Carbon Activado",
                "Intercambiador",
                "Agua Purificada",
            ],
            width=230, height=40, corner_radius=8, state="readonly",
            font=fuente_texto, dropdown_font=fuente_texto,
            fg_color=theme.COLOR_CAMPO, text_color=theme.COLOR_TEXTO,
            border_color=theme.COLOR_BORDE_SUAVE, border_width=2,
            button_color=theme.COLOR_BORDE_SUAVE,
            button_hover_color=theme.COLOR_BOTON_HOVER,
            dropdown_fg_color=theme.COLOR_CAMPO,
            dropdown_text_color=theme.COLOR_TEXTO,
            dropdown_hover_color=theme.COLOR_HOVER_SUAVE,
        )
        self.combo_punto_muestreo.pack()
        self.combo_punto_muestreo.set("Agua Cruda")

        # 4. REGISTRO DE PARÁMETROS
        frame_parametros = ctk.CTkFrame(fila_params, fg_color="transparent")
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

            ctk.CTkLabel(
                frame_parametros, text=etiquetas[i], font=fuente_label,
                text_color=theme.COLOR_TEXTO,
            ).grid(
                row=0, column=i, sticky="w",
                padx=(0 if i == 0 else 8, 8), pady=(0, 5),
            )

            e = ctk.CTkEntry(
                frame_parametros, width=100, height=40, corner_radius=8,
                font=fuente_texto, fg_color=theme.COLOR_CAMPO,
                text_color=theme.COLOR_TEXTO,
                border_color=theme.COLOR_BORDE_SUAVE,
                validate="key", validatecommand=vcmd_decimal,
            )
            e.grid(
                row=1, column=i, sticky="ew",
                padx=(0 if i == 0 else 8, 8),
            )
            self.entradas.append(e)
        self.e_cloro, self.e_ph, self.e_dureza, self.e_sst, self.e_temp = self.entradas

        # BOTÓN REGISTRAR
        frame_boton = ctk.CTkFrame(fila_params, fg_color="transparent")
        frame_boton.pack(side="left", anchor="s", padx=(10, 0))

        self.btn_registrar = ctk.CTkButton(
            frame_boton, text="Registrar", width=130, height=40,
            corner_radius=10, font=fuente_label,
            fg_color=theme.COLOR_BOTON, hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.accion_registrar_parametros,
        )
        self.btn_registrar.pack()

        # 5. HISTORIAL
        self.btn_historial = ctk.CTkButton(
            self,
            text="Ver historial ▼",
            font=fuente_label,
            text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            width=170,
            height=40,
            corner_radius=10,
            border_width=2,
            border_color=theme.COLOR_BORDE_SUAVE,
            fg_color="transparent",
            command=self.alternar_historial_parametros,
        )
        self.btn_historial.pack(anchor="w", padx=20, pady=(25, 10))

        self.frame_historial = ctk.CTkFrame(self, fg_color="transparent")

        estilo = ttk.Style()
        estilo.theme_use("clam")
        escala = self._get_widget_scaling()

        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure(
            "Treeview",
            background=theme.COLOR_CAMPO,
            fieldbackground=theme.COLOR_CAMPO,
            foreground=theme.COLOR_TEXTO,
            borderwidth=0,
            rowheight=int(34 * escala),
            font=(theme.FUENTE, int(12 * escala)),
        )
        estilo.configure(
            "Treeview.Heading",
            background=theme.COLOR_TARJETA,
            foreground=theme.COLOR_TEXTO,
            font=(theme.FUENTE, int(12 * escala), "bold"),
            relief="flat",
            padding=int(6 * escala),
        )
        estilo.map(
            "Treeview",
            background=[("selected", theme.COLOR_BOTON)],
            foreground=[("selected", theme.COLOR_TEXTO_BOTON)],
        )
        estilo.map("Treeview.Heading", background=[("active", theme.COLOR_HOVER_SUAVE)])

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
        
        ctk.CTkLabel(
            self.frame_historial,
            text="Las filas en rojo tienen cloro, pH, dureza o SST fuera de norma (NOM-127).",
            font=ctk.CTkFont(family=theme.FUENTE, size=12),
            text_color=theme.COLOR_TEXTO_SUAVE,
        ).pack(anchor="w", padx=30, pady=(0, 6))

        tabla_frame = ctk.CTkFrame(
            self.frame_historial, corner_radius=10,
            fg_color=theme.COLOR_CAMPO,
            border_width=1, border_color=theme.COLOR_BORDE_SUAVE,
        )
        tabla_frame.pack(fill="both", expand=True, padx=30, pady=(0, 10))

        self.tabla_parametros = ttk.Treeview(
            tabla_frame, columns=columnas, show="headings", height=5
        )
        self.tabla_parametros.tag_configure(
            "fuera_norma",
            background=theme.COLOR_FILA_ALERTA,
            foreground=theme.COLOR_PELIGRO,
        )
        for col, texto in zip(columnas, encabezados):
            self.tabla_parametros.heading(col, text=texto)
            self.tabla_parametros.column(
                col, anchor="center", width=int(110 * escala)
            )

        scroll = ctk.CTkScrollbar(
            tabla_frame, orientation="vertical",
            command=self.tabla_parametros.yview,
            fg_color=theme.COLOR_CAMPO,
            button_color=theme.COLOR_BORDE_SUAVE,
            button_hover_color=theme.COLOR_BOTON_HOVER,
        )
        self.tabla_parametros.configure(yscrollcommand=scroll.set)
        self.tabla_parametros.pack(
            side="left", fill="both", expand=True, padx=6, pady=6
        )
        scroll.pack(side="right", fill="y", padx=(0, 4), pady=6)

        self.cargar_tabla_parametros()

        frame_botones = ctk.CTkFrame(self.frame_historial, fg_color="transparent")
        frame_botones.pack(anchor="w", padx=30, pady=(0, 15))

        ctk.CTkButton(
            frame_botones, text="Editar seleccionado", height=38,
            corner_radius=10, font=fuente_label,
            fg_color=theme.COLOR_BOTON, hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.iniciar_edicion,
        ).pack(side="left", padx=(0, 10))
        ctk.CTkButton(
            frame_botones, text="Eliminar seleccionado", height=38,
            corner_radius=10, font=fuente_label,
            fg_color=theme.COLOR_PELIGRO, hover_color=theme.COLOR_PELIGRO,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self.eliminar_seleccionado,
        ).pack(side="left", padx=(0, 10))
        ctk.CTkButton(
            frame_botones, text="Cancelar edición", height=38,
            corner_radius=10, font=fuente_texto, fg_color="transparent",
            text_color=theme.COLOR_TEXTO, hover_color=theme.COLOR_HOVER_SUAVE,
            border_width=2, border_color=theme.COLOR_BORDE_SUAVE,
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
    def _a_numero(self, valor):
        try:
            return float(str(valor).replace(",", "."))
        except ValueError:
            return None

    def _fuera_de_norma(self, registro):
        cloro = self._a_numero(registro[3])
        ph = self._a_numero(registro[4])
        dureza = self._a_numero(registro[5])
        sst = self._a_numero(registro[6])
        avisos = ParametrosController.revisar_normas(cloro, ph, dureza, sst)
        return len(avisos) > 0

    def alternar_historial_parametros(self):
        if self.historial_visible:
            self.frame_historial.pack_forget()
            self.btn_historial.configure(text="Ver historial ▼")
            self.historial_visible = False
        else:
            self.frame_historial.pack(fill="both", expand=True)
            self.btn_historial.configure(text="Ocultar historial ▲")
            self.historial_visible = True

    def cargar_tabla_parametros(self):
        for fila in self.tabla_parametros.get_children():
            self.tabla_parametros.delete(fila)
        self.registros = {}

        for r in ParametrosController.listar_parametros():
            id_log = r[0]
            self.registros[str(id_log)] = r
            valores = ["-" if v is None else v for v in r[1:]]
            fuera = self._fuera_de_norma(r)
            self.tabla_parametros.insert(
                "", "end", iid=str(id_log), values=valores,
                tags=("fuera_norma",) if fuera else (),
            )

    def accion_registrar_parametros(self):
        punto_nombre = self.combo_punto_muestreo.get()

        try:
            cloro = self._leer_numero_o_none(self.e_cloro)
            ph = self._leer_numero_o_none(self.e_ph)
            dureza = self._leer_numero_o_none(self.e_dureza)
            sst = self._leer_numero_o_none(self.e_sst)
            temp = self._leer_numero_o_none(self.e_temp)
        except ValueError:
            avisar(self,
                "Error de Validación",
                "Revisa los parámetros: deben ser números válidos.", tipo="error"
            )
            return

        avisos = ParametrosController.revisar_normas(
            cloro, ph, dureza, sst, punto_nombre=punto_nombre
        )
        if avisos:
            seguir = confirmar(
                self,
                "Fuera de norma (NOM-127)",
                "\n".join(avisos) + "\n\n¿Quieres guardarlo de todos modos?",
                texto_si="Guardar de todos modos",
                texto_no="Cancelar",
                peligro=True,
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
            avisar(self,titulo_error, mensaje, tipo="error")

    def iniciar_edicion(self):
        seleccion = self.tabla_parametros.selection()
        if not seleccion:
            avisar(self, "Aviso", "Selecciona un registro para editar.")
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

        self.btn_registrar.configure(text="Actualizar")

    def eliminar_seleccionado(self):
        seleccion = self.tabla_parametros.selection()
        if not seleccion:
            avisar(self,"Aviso", "Selecciona un registro para eliminar.")
            return

        iid = seleccion[0]
        if confirmar(self,"Confirmar", "¿Deseas eliminar el registro seleccionado?",
                     texto_si="Eliminar",
                     texto_no="Cancelar",
                     peligro=True,):
            exito, mensaje = ParametrosController.eliminar_parametros(int(iid))
            if exito:
                if self.id_editando == int(iid):
                    self.salir_edicion()
                self.cargar_tabla_parametros()
            else:
                avisar(self, "Error BD", mensaje, tipo="error")

    def salir_edicion(self):
        self.id_editando = None
        for e in self.entradas:
            e.delete(0, tk.END)
        self.btn_registrar.configure(text="Registrar")