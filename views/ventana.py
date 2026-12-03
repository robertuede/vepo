import ctypes
from styles import theme


def _colorref(hex_color):
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return r | (g << 8) | (b << 16)


def _aplicar(ventana):
    if not ventana.winfo_exists():
        return
    try:
        hwnd = ctypes.windll.user32.GetParent(ventana.winfo_id()) or ventana.winfo_id()
        for atributo, color in (
            (35, theme.COLOR_FONDO),
            (36, theme.COLOR_TEXTO),
            (34, theme.COLOR_BORDE_SUAVE),
        ):
            valor = ctypes.c_int(_colorref(color))
            ctypes.windll.dwmapi.DwmSetWindowAttribute(
                hwnd, atributo, ctypes.byref(valor), ctypes.sizeof(valor)
            )
    except Exception:
        pass


def estilizar_ventana(ventana, espera=300):
    ventana.after(espera, lambda: _aplicar(ventana))