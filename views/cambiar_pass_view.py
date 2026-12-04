import customtkinter as ctk
from styles import theme
from views.dialogo import avisar
from controllers.cambiar_pass_controller import CambiarPassController
from views.ventana import estilizar_ventana


class CambiarPassView(ctk.CTkToplevel):
    def __init__(self, parent, nombre_usuario):
        super().__init__(parent, fg_color=theme.COLOR_TARJETA)
        self.nombre_usuario = nombre_usuario

        self.title("Cambiar Contraseña"),estilizar_ventana(self)
        self.resizable(False, False)
        self.transient(parent)
        self.geometry("400x380")

        self._construir_ui()

        self.update_idletasks()
        x = parent.winfo_rootx() + (parent.winfo_width() - self.winfo_reqwidth()) // 2
        y = parent.winfo_rooty() + (parent.winfo_height() - self.winfo_reqheight()) // 2
        self.geometry(f"+{x}+{y}")

        self.after(150, self._tomar_foco)

    def _tomar_foco(self):
        if self.winfo_exists():
            self.grab_set()
            self.txt_actual.focus_set()

    def _construir_ui(self):
        fuente_titulo = ctk.CTkFont(family=theme.FUENTE, size=22, weight="bold")
        fuente_label = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")
        fuente_texto = ctk.CTkFont(family=theme.FUENTE, size=14)

        ctk.CTkLabel(
            self, text="Cambiar Contraseña", font=fuente_titulo,
            text_color=theme.COLOR_TEXTO,
        ).pack(anchor="w", padx=30, pady=(25, 10))

        def crear_campo(texto):
            ctk.CTkLabel(
                self, text=texto, font=fuente_label,
                text_color=theme.COLOR_TEXTO,
            ).pack(anchor="w", padx=30, pady=(8, 3))

            fila = ctk.CTkFrame(self, fg_color="transparent")
            fila.pack(padx=30)

            entrada = ctk.CTkEntry(
                fila, width=235, height=38, corner_radius=8, show="*",
                font=fuente_texto, fg_color=theme.COLOR_CAMPO,
                text_color=theme.COLOR_TEXTO,
                border_color=theme.COLOR_BORDE_SUAVE,
            )
            entrada.pack(side="left")

            boton = ctk.CTkButton(
                fila, text="VER", width=80, height=38, corner_radius=8,
                font=ctk.CTkFont(family=theme.FUENTE, size=12, weight="bold"),
                fg_color="transparent", text_color=theme.COLOR_TEXTO,
                hover_color=theme.COLOR_HOVER_SUAVE,
                border_width=2, border_color=theme.COLOR_BORDE_SUAVE,
            )
            boton.configure(command=lambda: self._alternar_ver(entrada, boton))
            boton.pack(side="left", padx=(5, 0))

            return entrada

        self.txt_actual = crear_campo("Contraseña actual")
        self.txt_nueva = crear_campo("Nueva contraseña")
        self.txt_confirmar = crear_campo("Confirmar nueva contraseña")

        ctk.CTkButton(
            self, text="Guardar cambio", height=42, corner_radius=10,
            font=fuente_label, fg_color=theme.COLOR_BOTON,
            hover_color=theme.COLOR_BOTON_HOVER,
            text_color=theme.COLOR_TEXTO_BOTON,
            command=self._guardar_cambio,
        ).pack(fill="x", padx=30, pady=(22, 25))

    def _alternar_ver(self, entrada, boton):
        if entrada.cget("show") == "*":
            entrada.configure(show="")
            boton.configure(text="OCULTAR")
        else:
            entrada.configure(show="*")
            boton.configure(text="VER")

    def _guardar_cambio(self):
        exito, mensaje = CambiarPassController.cambiar_contrasena(
            self.nombre_usuario,
            self.txt_actual.get(),
            self.txt_nueva.get(),
            self.txt_confirmar.get(),
        )

        if exito:
            avisar(self,"Éxito", mensaje)
            self.destroy()
        else:
            avisar(self,"Error", mensaje, tipo="error")
            self.grab_set()