from controllers.connection import crear_conexion


class ParametrosModel:

    @staticmethod
    def guardar_sampling_log(id_employee):
        """Inserta un registro en agua_inmaculada.sampling_log y devuelve su id_sampling_log."""
        conexion = crear_conexion()
        if conexion is None:
            return None
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.sampling_log (id_employee)
                        VALUES (%s)
                        RETURNING id_sampling_log;
                        """,
                        (id_employee,),
                    )
                    fila = cursor.fetchone()
                    return fila[0] if fila else None
        except Exception as error:
            print(f"Error en base de datos al guardar log de muestreo: {error}")
            return None
        finally:
            conexion.close()

    @staticmethod
    def guardar_registro(id_employee, chlorine, ph, hardness, sst, temperature):
        """Guarda el log de muestreo y sus parámetros en una sola transacción."""
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.sampling_log (id_employee)
                        VALUES (%s)
                        RETURNING id_sampling_log;
                        """,
                        (id_employee,),
                    )
                    id_log = cursor.fetchone()[0]

                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.parameter_measurement
                            (id_sampling_log, chlorine, ph, hardness, sst, temperature)
                        VALUES (%s, %s, %s, %s, %s, %s);
                        """,
                        (id_log, chlorine, ph, hardness, sst, temperature),
                    )
            return True
        except Exception as error:
            print(f"Error en base de datos al guardar registro: {error}")
            return False
        finally:
            conexion.close()

    @staticmethod
    def obtener_parametros(limite=100):
        conexion = crear_conexion()
        if conexion is None:
            return []
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT l.id_sampling_log, l.id_employee,
                               m.id_measurement, m.chlorine, m.ph,
                               m.hardness, m.sst, m.temperature
                        FROM agua_inmaculada.sampling_log l
                        LEFT JOIN agua_inmaculada.parameter_measurement m
                             ON m.id_sampling_log = l.id_sampling_log
                        ORDER BY l.id_sampling_log DESC
                        LIMIT %s;
                        """,
                        (limite,),
                    )
                    return cursor.fetchall()
        except Exception as error:
            print(f"Error en base de datos al obtener parámetros: {error}")
            return []
        finally:
            conexion.close()

    @staticmethod
    def actualizar_registro(id_log, chlorine, ph, hardness, sst, temperature):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        UPDATE agua_inmaculada.parameter_measurement
                        SET chlorine = %s, ph = %s, hardness = %s, sst = %s, temperature = %s
                        WHERE id_sampling_log = %s;
                        """,
                        (chlorine, ph, hardness, sst, temperature, id_log),
                    )
                    if cursor.rowcount == 0:
                        cursor.execute(
                            """
                            INSERT INTO agua_inmaculada.parameter_measurement
                                (id_sampling_log, chlorine, ph, hardness, sst, temperature)
                            VALUES (%s, %s, %s, %s, %s, %s);
                            """,
                            (id_log, chlorine, ph, hardness, sst, temperature),
                        )
            return True
        except Exception as error:
            print(f"Error en base de datos al actualizar registro: {error}")
            return False
        finally:
            conexion.close()

    @staticmethod
    def eliminar_registro(id_log):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        "DELETE FROM agua_inmaculada.parameter_measurement WHERE id_sampling_log = %s;",
                        (id_log,),
                    )
                    cursor.execute(
                        "DELETE FROM agua_inmaculada.sampling_log WHERE id_sampling_log = %s;",
                        (id_log,),
                    )
            return True
        except Exception as error:
            print(f"Error en base de datos al eliminar registro: {error}")
            return False
        finally:
            conexion.close()