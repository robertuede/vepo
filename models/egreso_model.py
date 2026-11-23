from controllers.connection import crear_conexion


class EgresoModel:

    @staticmethod
    def obtener_id_employee_por_username(username):
        conexion = crear_conexion()
        if conexion is None:
            return None
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT id_employee
                        FROM agua_inmaculada.logeo
                        WHERE username = %s;
                        """,
                        (username,),
                    )
                    resultado = cursor.fetchone()
                    return resultado[0] if resultado else None
        except Exception as error:
            print(f"Error en base de datos al obtener empleado: {error}")
            return None
        finally:
            conexion.close()

    @staticmethod
    def get_expenditures():
        conexion = crear_conexion()
        if conexion is None:
            return []
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT id_expenditures, id_employee, date, reason, amount
                        FROM agua_inmaculada.expenditures
                        ORDER BY id_expenditures DESC;
                        """
                    )
                    return cursor.fetchall()
        except Exception as error:
            print(f"Error en base de datos al obtener egresos: {error}")
            return []
        finally:
            conexion.close()

    @staticmethod
    def guardar(id_employee, fecha_sql, reason, cantidad):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.expenditures (id_employee, date, reason, amount)
                        VALUES (%s, %s, %s, %s);
                        """,
                        (id_employee, fecha_sql, reason, cantidad),
                    )
            return True
        except Exception as error:
            print(f"Error en base de datos al guardar egreso: {error}")
            return False
        finally:
            conexion.close()

    @staticmethod
    def actualizar(id_expenditures, fecha_sql, reason, cantidad):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        UPDATE agua_inmaculada.expenditures
                        SET date = %s, reason = %s, amount = %s
                        WHERE id_expenditures = %s;
                        """,
                        (fecha_sql, reason, cantidad, id_expenditures),
                    )
            return True
        except Exception as error:
            print(f"Error en base de datos al actualizar egreso: {error}")
            return False
        finally:
            conexion.close()

    @staticmethod
    def eliminar(id_expenditures):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        "DELETE FROM agua_inmaculada.expenditures WHERE id_expenditures = %s;",
                        (id_expenditures,),
                    )
            return True
        except Exception as error:
            print(f"Error en base de datos al eliminar egreso: {error}")
            return False
        finally:
            conexion.close()