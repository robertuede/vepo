from psycopg2.extras import RealDictCursor
from controllers.connection import crear_conexion


class CambiarPassModel:

    @staticmethod
    def verificar_contrasena_actual(username, password_actual):
        conexion = crear_conexion()
        if conexion is None:
            return False, "No se pudo conectar a la base de datos."

        try:
            with conexion.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(
                    """
                    SELECT password
                    FROM agua_inmaculada.logeo
                    WHERE username = %s;
                    """,
                    (username,),
                )
                fila = cursor.fetchone()
                if not fila:
                    return False, "Usuario no encontrado."

                if fila["password"] != password_actual:
                    return False, "La contraseña actual es incorrecta."

                return True, ""
        except Exception as error:
            print(f"Error al verificar contraseña actual: {error}")
            return False, "Error al consultar el usuario en la base de datos."
        finally:
            conexion.close()

    @staticmethod
    def actualizar_contrasena(username, nueva_password):
        conexion = crear_conexion()
        if conexion is None:
            return False

        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        UPDATE agua_inmaculada.logeo
                        SET password = %s
                        WHERE username = %s;
                        """,
                        (nueva_password, username),
                    )
                    return cursor.rowcount > 0
        except Exception as error:
            print(f"Error al actualizar contraseña: {error}")
            return False
        finally:
            conexion.close()