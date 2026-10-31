from datetime import datetime
import os
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

class DashboardVentana:
  def __init__(self, root, nombre_usuario, on_registrar_callback=None):
    self.root = root
    self.root.title("Panel Principal - vepo")
    self.root.geometry("1920x1080")
    self.root.resizable(True, True)
    self.root.config(bg="#2b2b2b")  # Fondo oscuro general
    
    # Callback opcional que viene desde un controlador o flujo principal
    self.on_registrar_callback = on_registrar_callback

    # ==========================================================
    # BARRA SUPERIOR (Contiene navegación y cerrar sesión)
    # ==========================================================
    top_bar = tk.Frame(self.root, bg="#2b2b2b")
    top_bar.pack(side="top", fill="x", padx=15, pady=10)

    # Contenedor izquierdo dentro de la barra (para apilar "vepo" y el mensaje)
    left_titles_frame = tk.Frame(top_bar, bg="#2b2b2b")
    left_titles_frame.pack(side="left", anchor="nw")

    # Botones de navegación para cambiar vistas
    btn_ingresos = tk.Button(
        top_bar,
        text="Ingresos",
        font=("Helvetica", 10, "bold"),
        bg="#4CAF50",
        fg="black",
        cursor="hand2",
        command=lambda: self.mostrar_vista("ingresos"),
    )
    btn_ingresos.pack(side="left", padx=5)

    btn_egresos = tk.Button(
        top_bar,
        text="Egresos",
        font=("Helvetica", 10, "bold"),
        bg="#FF9800",
        fg="black",
        cursor="hand2",
        command=lambda: self.mostrar_vista("egresos"),
    )
    btn_egresos.pack(side="left", padx=5)

    lbl_vepo = tk.Label(
        left_titles_frame,
        text="vepo",
        font=("Comic Sans MS", 10, "bold"),
        fg="white",
        bg="#2b2b2b",
        anchor="w",
    )
    lbl_vepo.pack(anchor="w")

    # Mensaje de bienvenida
    lbl_mensaje = tk.Label(
        left_titles_frame,
        text=f"¡Bienvenido al Sistema! | Usuario: {nombre_usuario}",
        font=("Helvetica", 10, "bold"),
        fg="white",
        bg="#2b2b2b",
        anchor="w",
    )
    lbl_mensaje.pack(anchor="w", pady=(2, 0))

    # Botón cerrar sesión (Alineado a la derecha en la barra superior)
    btn_cerrar_sesion = tk.Button(
        top_bar,
        text="Cerrar Sesión",
        font=("Helvetica", 11, "bold"),
        bg="#f44336",
        fg="white",
        cursor="hand2",
        command=self.cerrar_sesion,
    )
    btn_cerrar_sesion.pack(side="right", anchor="ne")

    # ==========================================================
    # CONTENEDOR PRINCIPAL (Donde cambian dinámicamente las vistas)
    # ==========================================================
    self.content_area = tk.Frame(self.root, bg="#2b2b2b")
    self.content_area.pack(fill="both", expand=True, padx=10, pady=10)

    # Cargar la vista por defecto al iniciar
    self.mostrar_vista("ingresos")

  def cerrar_sesion(self):
    if messagebox.askyesno(
        "Cerrar Sesión", "¿Estás seguro de que deseas cerrar la sesión?"
    ):
      self.root.destroy()
      from views.login_view import LoginVentana

      root_login = tk.Tk()
      LoginVentana(root_login)
      root_login.mainloop()

  def mostrar_vista(self, tipo):
    """Limpia el contenedor central y carga la vista seleccionada."""
    for widget in self.content_area.winfo_children():
      widget.destroy()

    if tipo == "ingresos":
      self.construir_vista_ingresos()
    elif tipo == "egresos":
      self.construir_vista_egresos()

  def construir_vista_ingresos(self):
    # Título de la sección
    lbl_titulo = tk.Label(
        self.content_area,
        text="Registrar Ingreso",
        font=("Helvetica", 14, "bold"),
        fg="white",
        bg="#2b2b2b",
    )
    lbl_titulo.pack(anchor="w", padx=20, pady=(10, 15))

    # Contenedor en fila para los campos del formulario
    form_frame = tk.Frame(self.content_area, bg="#2b2b2b")
    form_frame.pack(anchor="w", padx=20, pady=5)

    # ================= 1. CAMPO FECHA MANUAL =================
    frame_fecha = tk.Frame(form_frame, bg="#2b2b2b")
    frame_fecha.pack(side="left", padx=(0, 30), anchor="n")

    tk.Label(
        frame_fecha,
        text="Fecha (dd/mm/aaaa)",
        font=("Helvetica", 10, "bold"),
        fg="white",
        bg="#2b2b2b",
    ).pack(anchor="w", pady=(0, 5))

    self.entrada_fecha = tk.Entry(
        frame_fecha,
        font=("Helvetica", 11),
        width=15,
        bg="#3b3b3b",
        fg="white",
        insertbackground="white",
        borderwidth=1,
        relief="solid"
    )
    self.entrada_fecha.pack(ipady=4)
    self.entrada_fecha.insert(0, datetime.now().strftime("%d/%m/%Y"))

    # ================= 2. TIPO DE VENTA (RADIOBUTTONS) =================
    frame_tipo = tk.Frame(form_frame, bg="#2b2b2b")
    frame_tipo.pack(side="left", padx=(0, 30), anchor="n")

    tk.Label(
        frame_tipo,
        text="Tipo de venta",
        font=("Helvetica", 10, "bold"),
        fg="white",
        bg="#2b2b2b",
    ).pack(anchor="w", pady=(0, 5))

    self.tipo_venta_var = tk.StringVar(value="Ventana")

    opciones_venta = ["Ventana", "Ruta", "Garrafones"]
    for opc in opciones_venta:
      rb = tk.Radiobutton(
          frame_tipo,
          text=opc,
          variable=self.tipo_venta_var,
          value=opc,
          font=("Helvetica", 10),
          fg="white",
          bg="#2b2b2b",
          selectcolor="#3b3b3b",
          activebackground="#2b2b2b",
          activeforeground="white",
      )
      rb.pack(anchor="w", pady=2)

    # ================= 3. CAMPO CANTIDAD =================
    frame_cantidad = tk.Frame(form_frame, bg="#2b2b2b")
    frame_cantidad.pack(side="left", padx=(0, 30), anchor="n")

    tk.Label(
        frame_cantidad,
        text="Cantidad",
        font=("Helvetica", 10, "bold"),
        fg="white",
        bg="#2b2b2b",  # Corregido de negro puro a coherente con el tema
    ).pack(anchor="w", pady=(0, 5))

    self.entrada_cantidad = tk.Entry(
        frame_cantidad,
        font=("Helvetica", 11),
        width=15,
        bg="#3b3b3b",  # Corregido a gris oscuro unificado
        fg="white",
        insertbackground="white",
        borderwidth=1,
        relief="solid"
    )
    self.entrada_cantidad.pack(ipady=4)

    # ================= 4. BOTÓN REGISTRAR =================
    frame_boton = tk.Frame(form_frame, bg="#2b2b2b")
    frame_boton.pack(side="left", anchor="s", pady=(22, 0))

    btn_registrar = tk.Button(
        frame_boton,
        text="Registrar",
        font=("Helvetica", 11, "bold"),
        bg="#245f8a",  # Color azul corporativo consistente con tus botones anteriores
        fg="white",
        cursor="hand2",
        padx=15,
        pady=4,
        command=self.accion_registrar_ingreso,
    )
    btn_registrar.pack()

  def accion_registrar_ingreso(self):
    """Captura los datos y los envía al controlador externo si está definido"""
    fecha = self.entrada_fecha.get()
    tipo = self.tipo_venta_var.get()
    cantidad = self.entrada_cantidad.get()

    if self.on_registrar_callback:
      # Si se proporcionó un controlador externo, se invoca
      exito = self.on_registrar_callback(fecha, tipo, cantidad)
      if exito:
        self.entrada_cantidad.delete(0, tk.END)
    else:
      # Comportamiento por defecto si opera de forma aislada
      print(f"Registrando -> Fecha: {fecha} | Tipo: {tipo} | Cantidad: {cantidad}")
      messagebox.showinfo("Éxito", f"Ingreso de {tipo} registrado correctamente.")

  def construir_vista_egresos(self):
    """Diseño exclusivo para la vista de Egresos"""
    lbl_titulo = tk.Label(
        self.content_area,
        text="Gestión de Egresos",
        font=("Helvetica", 16, "bold"),
        fg="white",
        bg="#2b2b2b",
    )
    lbl_titulo.pack(pady=10)

    lbl_info = tk.Label(
        self.content_area,
        text="Aquí van los registros y formularios de egresos.",
        font=("Helvetica", 11),
        fg="#cccccc",
        bg="#2b2b2b",
    )
    lbl_info.pack(pady=5)