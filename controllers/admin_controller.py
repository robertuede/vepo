from models.admin_model import AdminModel, ESTATUS, ROLES
class AdminController:

    @staticmethod
    def preparar_password(password):
        # Reemplaza esto por tu función real de hash/encriptación si ya usas una
        return password

    @staticmethod
    def listar_usuarios():
        return AdminModel.obtener_usuarios()

    @staticmethod
    def registrar_usuario(datos_formulario):
        username = (datos_formulario.get("username") or "").strip()
        nombre = (datos_formulario.get("name") or "").strip()
        apellido = (datos_formulario.get("lastname") or "").strip()
        password = datos_formulario.get("password") or ""

        if not username or not nombre or not apellido or not password:
            return False, "Completa los campos obligatorios (usuario, nombre, apellido y contraseña)."

        if AdminModel.username_existe(username):
            return False, f"El nombre de usuario '{username}' ya existe."

        id_rol = ROLES.get(datos_formulario.get("rol"), ROLES["Empleado"])
        id_status = ESTATUS.get(datos_formulario.get("estatus"), ESTATUS["Activo"])

        payload = {
            **datos_formulario,
            "username": username,
            "name": nombre,
            "lastname": apellido,
            "password": AdminController.preparar_password(password),
            "id_rol": id_rol,
            "id_status": id_status,
        }

        if AdminModel.crear_usuario(payload):
            return True, "Usuario creado correctamente."
        return False, "No se pudo crear el usuario en la base de datos."

    @staticmethod
    def editar_usuario(id_emp, datos_formulario):
        if not id_emp:
            return False, "Selecciona un usuario válido para actualizar."

        username = (datos_formulario.get("username") or "").strip()
        if not username:
            return False, "El nombre de usuario es obligatorio."

        id_rol = ROLES.get(datos_formulario.get("rol"), ROLES["Empleado"])
        id_status = ESTATUS.get(datos_formulario.get("estatus"), ESTATUS["Activo"])

        raw_pass = datos_formulario.get("password")
        password_final = (
            AdminController.preparar_password(raw_pass)
            if raw_pass
            else None
        )

        payload = {
            **datos_formulario,
            "username": username,
            "password": password_final,
            "id_rol": id_rol,
            "id_status": id_status,
        }

        if AdminModel.actualizar_usuario(id_emp, payload):
            return True, "Usuario actualizado correctamente."
        return False, "No se pudo actualizar el usuario."