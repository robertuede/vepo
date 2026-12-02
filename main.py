import customtkinter as ctk
from views.login_view import LoginVentana

if __name__ == "__main__":
    root = ctk.CTk()
    app = LoginVentana(root)
    root.mainloop()