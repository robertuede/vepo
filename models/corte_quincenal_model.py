from controllers.connection import crear_conexion


class CorteQuincenalModel:

    @staticmethod
    def guardar_corte(id_employee, fecha_corte_sql, fecha_inicio_sql, fecha_fin_sql, monto):
        conexion = crear_conexion()
        if conexion is None:
            return False, "No se pudo conectar a la base de datos."
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.closings_cash
                            (id_employee, date, date_start, date_finish, amount)
                        VALUES (%s, %s, %s, %s, %s);
                        """,
                        (id_employee, fecha_corte_sql, fecha_inicio_sql, fecha_fin_sql, monto),
                    )
            return True, "Guardado correctamente."
        except Exception as error:
            print(f"[SQL ERROR closings_cash]: {error}")
            return False, str(error)
        finally:
            conexion.close()

    @staticmethod
    def obtener_cortes():
        conexion = crear_conexion()
        if conexion is None:
            return []
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT id_closing_cash, id_employee, date, date_start, date_finish, amount
                        FROM agua_inmaculada.closings_cash
                        ORDER BY id_closing_cash DESC;
                        """
                    )
                    return cursor.fetchall()
        except Exception as error:
            print(f"Error en base de datos al consultar cortes quincenales: {error}")
            return []
        finally:
            conexion.close()