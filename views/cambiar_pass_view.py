import tkinter as tk
from tkinter import messagebox
from controllers.cambiar_pass_controller import CambiarPassController

class CambiarPassView(tk.Toplevel):
    def __init__(self, parent, nombre_usuario):
        super().__init__(parent)
        self.nombre_usuario = nombre_usuario

        self.title("Cambiar Contraseña")
        self.geometry("380x310")
        self.resizable(False, False)
        self.config(bg="#2b2b2b")
        self.transient(parent)
        self.grab_set()

        self.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() // 2) - 190
        y = parent.winfo_y() + (parent.winfo_height() // 2) - 155
        self.geometry(f"+{x}+{y}")

        self._construir_ui()

    def _construir_ui(self):
        tk.Label(
            self,
            text="Cambiar Contraseña",
            font=("Helvetica", 12, "bold"),
            fg="white",
            bg="#2b2b2b",
        ).pack(pady=(15, 10))

        frame_inputs = tk.Frame(self, bg="#2b2b2b")
        frame_inputs.pack(padx=20, pady=5, fill="x")

        tk.Label(
            frame_inputs,
            text="Contraseña actual:",
            fg="white",
            bg="#2b2b2b",
            font=("Helvetica", 9),
        ).pack(anchor="w")
        self.txt_actual = tk.Entry(
            frame_inputs,
            show="*",
            bg="#3b3b3b",
            fg="white",
            insertbackground="white",
            font=("Helvetica", 10),
        )
        self.txt_actual.pack(fill="x", pady=(0, 10), ipady=3)

        tk.Label(
            frame_inputs,
            text="Nueva contraseña:",
            fg="white",
            bg="#2b2b2b",
            font=("Helvetica", 9),
        ).pack(anchor="w")
        self.txt_nueva = tk.Entry(
            frame_inputs,
            show="*",
            bg="#3b3b3b",
            fg="white",
            insertbackground="white",
            font=("Helvetica", 10),
        )
        self.txt_nueva.pack(fill="x", pady=(0, 10), ipady=3)

        tk.Label(
            frame_inputs,
            text="Confirmar nueva contraseña:",
            fg="white",
            bg="#2b2b2b",
            font=("Helvetica", 9),
        ).pack(anchor="w")
        self.txt_confirmar = tk.Entry(
            frame_inputs,
            show="*",
            bg="#3b3b3b",
            fg="white",
            insertbackground="white",
            font=("Helvetica", 10),
        )
        self.txt_confirmar.pack(fill="x", pady=(0, 12), ipady=3)

        tk.Button(
            self,
            text="Guardar Cambio",
            bg="#245f8a",
            fg="white",
            font=("Helvetica", 10, "bold"),
            bd=0,
            pady=6,
            cursor="hand2",
            command=self._guardar_cambio,
        ).pack(fill="x", padx=20, pady=5)

        self.txt_actual.focus_set()

    def _guardar_cambio(self):
        exito, mensaje = CambiarPassController.cambiar_contrasena(
            self.nombre_usuario,
            self.txt_actual.get(),
            self.txt_nueva.get(),
            self.txt_confirmar.get(),
        )

        if exito:
            messagebox.showinfo("Éxito", mensaje, parent=self)
            self.destroy()
        else:
            messagebox.showerror("Error", mensaje, parent=self)