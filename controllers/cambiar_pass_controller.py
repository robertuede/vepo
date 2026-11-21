from models.cambiar_pass_model import CambiarPassModel


class CambiarPassController:

    @staticmethod
    def cambiar_contrasena(username, pass_actual, pass_nueva, pass_confirmar=None):
        usuario_limpio = (username or "").strip()
        actual_limpia = (pass_actual or "").strip()
        nueva_limpia = (pass_nueva or "").strip()

        if not usuario_limpio:
            return False, "No hay una sesión de usuario activa."

        if not actual_limpia or not nueva_limpia:
            return False, "Completa la contraseña actual y la nueva contraseña."

        if pass_confirmar is not None and nueva_limpia != pass_confirmar.strip():
            return False, "La nueva contraseña y su confirmación no coinciden."

        if len(nueva_limpia) < 4:
            return False, "La nueva contraseña debe tener al menos 4 caracteres."

        if actual_limpia == nueva_limpia:
            return False, "La nueva contraseña debe ser distinta a la actual."

        ok_actual, msg_actual = CambiarPassModel.verificar_contrasena_actual(
            usuario_limpio, actual_limpia
        )
        if not ok_actual:
            return False, msg_actual

        if CambiarPassModel.actualizar_contrasena(usuario_limpio, nueva_limpia):
            return True, "Contraseña actualizada correctamente."

        return False, "No se pudo actualizar la contraseña en la base de datos."