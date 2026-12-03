import customtkinter as ctk
from views.login_view import LoginVentana

if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    root = ctk.CTk()
    app = LoginVentana(root)
    root.mainloop()