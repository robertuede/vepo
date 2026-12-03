import calendar
import datetime
import customtkinter as ctk
from styles import theme


class SelectorFecha(ctk.CTkFrame):
    MESES = [
        "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
        "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
    ]
    DIAS = ["L", "M", "M", "J", "V", "S", "D"]

    def __init__(self, parent, alto=40):
        super().__init__(parent, fg_color="transparent")
        self.fecha = datetime.date.today()
        self.popup = None

        self.boton = ctk.CTkButton(
            self, width=190, height=alto, corner_radius=8, anchor="w",
            font=ctk.CTkFont(family=theme.FUENTE, size=14),
            fg_color=theme.COLOR_CAMPO, hover_color=theme.COLOR_HOVER_SUAVE,
            text_color=theme.COLOR_TEXTO,
            border_width=2, border_color=theme.COLOR_BORDE_SUAVE,
            command=self._alternar_popup,
        )
        self.boton.pack()
        self._actualizar_texto()

    def get(self):
        return self.fecha.strftime("%d/%m/%Y")

    def set_date(self, fecha):
        self.fecha = fecha
        self._actualizar_texto()
    def _actualizar_texto(self):
        self.boton.configure(text=f"{self.get()}   ")

    def _alternar_popup(self):
        if self.popup is not None:
            self._cerrar()
        else:
            self._abrir()

    def _cerrar(self):
        if self.popup is not None:
            self.popup.destroy()
            self.popup = None

    def _cerrar_suave(self):
        self.popup.after(120, self._cerrar)

    def _abrir(self):
        self.mes_visible = self.fecha.month
        self.anio_visible = self.fecha.year
        fuente = ctk.CTkFont(family=theme.FUENTE, size=14)
        fuente_b = ctk.CTkFont(family=theme.FUENTE, size=15, weight="bold")

        self.popup = ctk.CTkToplevel(self)
        self.popup.overrideredirect(True)
        self.popup.transient(self.winfo_toplevel())
        self.popup.configure(fg_color=theme.COLOR_BORDE_SUAVE)
        self.popup.bind("<Escape>", lambda e: self._cerrar())

        marco = ctk.CTkFrame(
            self.popup, corner_radius=0, fg_color=theme.COLOR_CAMPO
        )
        marco.pack(padx=1, pady=1)

        encabezado = ctk.CTkFrame(marco, fg_color="transparent")
        encabezado.pack(fill="x", padx=10, pady=(10, 5))

        estilo_nav = dict(
            width=32, height=32, corner_radius=8, font=fuente_b,
            fg_color="transparent", text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
        )
        ctk.CTkButton(
            encabezado, text="«", command=lambda: self._cambiar_anio(-1), **estilo_nav
        ).pack(side="left")
        ctk.CTkButton(
            encabezado, text="◀", command=lambda: self._cambiar_mes(-1), **estilo_nav
        ).pack(side="left")
        ctk.CTkButton(
            encabezado, text="»", command=lambda: self._cambiar_anio(1), **estilo_nav
        ).pack(side="right")
        ctk.CTkButton(
            encabezado, text="▶", command=lambda: self._cambiar_mes(1), **estilo_nav
        ).pack(side="right")

        self.lbl_mes = ctk.CTkLabel(
            encabezado, text="", font=fuente_b, text_color=theme.COLOR_TEXTO
        )
        self.lbl_mes.pack(expand=True)

        self.cuadricula = ctk.CTkFrame(marco, fg_color="transparent")
        self.cuadricula.pack(padx=10, pady=(0, 5))

        pie = ctk.CTkFrame(marco, fg_color="transparent")
        pie.pack(fill="x", padx=10, pady=(0, 10))
        estilo_pie = dict(
            width=70, height=32, corner_radius=8, font=fuente,
            fg_color="transparent", text_color=theme.COLOR_TEXTO,
            hover_color=theme.COLOR_HOVER_SUAVE,
            border_width=1, border_color=theme.COLOR_BORDE_SUAVE,
        )
        ctk.CTkButton(
            pie, text="Hoy", command=self._ir_a_hoy, **estilo_pie
        ).pack(side="left")
        ctk.CTkButton(
            pie, text="Cerrar", command=self._cerrar_suave, **estilo_pie
        ).pack(side="right")

        self._dibujar_dias()

        self.update_idletasks()
        x = self.winfo_rootx()
        y = self.winfo_rooty() + self.winfo_height() + 4
        self.popup.geometry(f"+{x}+{y}")
        self.popup.focus_force()

    def _dibujar_dias(self):
        for widget in self.cuadricula.winfo_children():
            widget.destroy()

        self.lbl_mes.configure(
            text=f"{self.MESES[self.mes_visible - 1]} {self.anio_visible}"
        )
        fuente = ctk.CTkFont(family=theme.FUENTE, size=14)
        hoy = datetime.date.today()

        for col, letra in enumerate(self.DIAS):
            ctk.CTkLabel(
                self.cuadricula, text=letra, width=36, font=fuente,
                text_color=theme.COLOR_TEXTO_SUAVE,
            ).grid(row=0, column=col, pady=(0, 4))

        semanas = calendar.monthcalendar(self.anio_visible, self.mes_visible)
        for fila, semana in enumerate(semanas, start=1):
            for col, dia in enumerate(semana):
                if dia == 0:
                    continue
                fecha_dia = datetime.date(self.anio_visible, self.mes_visible, dia)
                es_elegido = fecha_dia == self.fecha
                es_hoy = fecha_dia == hoy
                ctk.CTkButton(
                    self.cuadricula, text=str(dia), width=36, height=34,
                    corner_radius=8, font=fuente,
                    fg_color=theme.COLOR_BOTON if es_elegido else "transparent",
                    text_color=(
                        theme.COLOR_TEXTO_BOTON if es_elegido else theme.COLOR_TEXTO
                    ),
                    hover_color=(
                        theme.COLOR_BOTON_HOVER if es_elegido
                        else theme.COLOR_HOVER_SUAVE
                    ),
                    border_width=1 if (es_hoy and not es_elegido) else 0,
                    border_color=theme.COLOR_BOTON,
                    command=lambda d=dia: self._elegir(d),
                ).grid(row=fila, column=col, padx=1, pady=1)

    def _cambiar_mes(self, cambio):
        mes = self.mes_visible + cambio
        if mes < 1:
            mes = 12
            self.anio_visible -= 1
        elif mes > 12:
            mes = 1
            self.anio_visible += 1
        self.mes_visible = mes
        self._dibujar_dias()

    def _cambiar_anio(self, cambio):
        self.anio_visible += cambio
        self._dibujar_dias()

    def _elegir(self, dia):
        self.set_date(datetime.date(self.anio_visible, self.mes_visible, dia))
        self._cerrar_suave()

    def _ir_a_hoy(self):
        self.set_date(datetime.date.today())
        self._cerrar_suave()

    def get_date(self):
        return self.fecha