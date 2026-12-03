import customtkinter as ctk
from styles import theme
from views.ventana import estilizar_ventana


def confirmar(parent, titulo, mensaje, texto_si="Sí", texto_no="No", peligro=False):
    resultado = {"valor": False}

    ventana = ctk.CTkToplevel(parent)
    ventana.title(titulo)
    estilizar_ventana(ventana)
    ventana.resizable(False, False)
    ventana.configure(fg_color=theme.COLOR_TARJETA)
    ventana.transient(parent.winfo_toplevel())

    def responder(valor):
        resultado["valor"] = valor
        ventana.destroy()

    ctk.CTkLabel(
        ventana, text=titulo, anchor="w",
        font=ctk.CTkFont(family=theme.FUENTE, size=20, weight="bold"),
        text_color=theme.COLOR_PELIGRO if peligro else theme.COLOR_TEXTO,
    ).pack(fill="x", padx=30, pady=(25, 8))

    ctk.CTkLabel(
        ventana, text=mensaje, width=420, anchor="w", justify="left",
        wraplength=420,
        font=ctk.CTkFont(family=theme.FUENTE, size=14),
        text_color=theme.COLOR_TEXTO,
    ).pack(padx=30)

    botones = ctk.CTkFrame(ventana, fg_color="transparent")
    botones.pack(anchor="e", padx=30, pady=25)

    fuente_btn = ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold")

    btn_no = ctk.CTkButton(
        botones, text=texto_no or "", height=38, corner_radius=10,
        font=fuente_btn, fg_color="transparent",
        text_color=theme.COLOR_TEXTO, hover_color=theme.COLOR_HOVER_SUAVE,
        border_width=2, border_color=theme.COLOR_BORDE_SUAVE,
        command=lambda: responder(False),
        )
    if texto_no is not None:
        btn_no.pack(side="left", padx=(0, 10))

    ctk.CTkButton(
        botones, text=texto_si, height=38, corner_radius=10,
        font=fuente_btn,
        fg_color=theme.COLOR_PELIGRO if peligro else theme.COLOR_BOTON,
        hover_color=theme.COLOR_PELIGRO_HOVER if peligro else theme.COLOR_BOTON_HOVER,
        text_color=theme.COLOR_TEXTO_BOTON,
        command=lambda: responder(True),
    ).pack(side="left")

    ventana.update_idletasks()
    top = parent.winfo_toplevel()
    x = top.winfo_rootx() + (top.winfo_width() - ventana.winfo_reqwidth()) // 2
    y = top.winfo_rooty() + (top.winfo_height() - ventana.winfo_reqheight()) // 2
    ventana.geometry(f"+{x}+{y}")

    def tomar_foco():
        if ventana.winfo_exists():
            ventana.grab_set()
            ventana.focus_force()

    ventana.after(100, tomar_foco)
    ventana.wait_window()
    return resultado["valor"]
def avisar(parent, titulo, mensaje, tipo="aviso"):
    confirmar(
        parent, titulo, mensaje,
        texto_si="Aceptar", texto_no=None,
        peligro=(tipo == "error"),
    )