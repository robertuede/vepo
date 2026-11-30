import customtkinter as ctk
from styles import theme


def mostrar_toast(parent, mensaje, tipo="info", duracion=2500):
    colores = {
        "info": theme.COLOR_BOTON,
        "error": theme.COLOR_PELIGRO,
    }
    color = colores.get(tipo, theme.COLOR_BOTON)

    toast = ctk.CTkToplevel(parent)
    toast.overrideredirect(True)
    toast.attributes("-topmost", True)
    toast.configure(fg_color=color)

    ctk.CTkLabel(
        toast, text=mensaje,
        font=ctk.CTkFont(family=theme.FUENTE, size=14, weight="bold"),
        text_color=theme.COLOR_TEXTO_BOTON,
    ).pack(padx=24, pady=14)

    parent.update_idletasks()
    toast.update_idletasks()
    ancho = toast.winfo_reqwidth()
    x = parent.winfo_rootx() + parent.winfo_width() - ancho - 20
    y = parent.winfo_rooty() + 20
    toast.geometry(f"+{x}+{y}")
    

    toast.after(duracion, toast.destroy)

