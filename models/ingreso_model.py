from controllers.connection import crear_conexion


class IngresoModel:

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
    def get_sells():
        conexion = crear_conexion()
        if conexion is None:
            return []
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT id_sell, id_employee, date, type, amount
                        FROM agua_inmaculada.sells
                        ORDER BY id_sell DESC;
                        """
                    )
                    return cursor.fetchall()
        except Exception as error:
            print(f"Error en base de datos al obtener ventas: {error}")
            return []
        finally:
            conexion.close()

    @staticmethod
    def guardar(id_employee, fecha_sql, tipo_venta, cantidad):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.sells (id_employee, date, type, amount)
                        VALUES (%s, %s, %s, %s);
                        """,
                        (id_employee, fecha_sql, tipo_venta, cantidad),
                    )
            return True
        except Exception as error:
            print(f"Error en base de datos al guardar ingreso: {error}")
            return False
        finally:
            conexion.close()

    @staticmethod
    def actualizar(id_sell, fecha_sql, tipo_venta, cantidad):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        UPDATE agua_inmaculada.sells
                        SET date = %s, type = %s, amount = %s
                        WHERE id_sell = %s;
                        """,
                        (fecha_sql, tipo_venta, cantidad, id_sell),
                    )
            return True
        except Exception as error:
            print(f"Error en base de datos al actualizar ingreso: {error}")
            return False
        finally:
            conexion.close()

    @staticmethod
    def eliminar(id_sell):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        "DELETE FROM agua_inmaculada.sells WHERE id_sell = %s;",
                        (id_sell,),
                    )
            return True
        except Exception as error:
            print(f"Error en base de datos al eliminar ingreso: {error}")
            return False
        finally:
            conexion.close()
    @staticmethod
    def obtener_por_rango_fechas(fecha_inicio, fecha_fin):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT id_sell, id_employee, date, type, amount
                        FROM agua_inmaculada.sells
                        WHERE date BETWEEN %s AND %s
                        ORDER BY date ASC, id_sell ASC;
                        """,
                        (fecha_inicio, fecha_fin),
                    )
                    return cursor.fetchall()
        except Exception as error:
            print(f"Error en base de datos al consultar corte quincenal: {error}")
            return False
        finally:
            conexion.close()