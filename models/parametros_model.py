from controllers.connection import crear_conexion


class ParametrosModel:
    @staticmethod
    def guardar_sampling_log(self, id_employee, date_time, id_sampling_point):
        """Guarda un registro de log de muestreo en la tabla agua_inmaculada.sampling_log."""
        conexion = crear_conexion()
        if conexion is not None:
            try:
                cursor = conexion.cursor()
                query = """
                    INSERT INTO agua_inmaculada.sampling_log (id_employee, date_time, id_sampling_point)
                    VALUES (%s, %s, %s);
                """
                cursor.execute(
                    query, (id_employee, date_time, id_sampling_point))
                conexion.commit()
                cursor.close()
                conexion.close()
                return True
            except Exception as error:
                print(
                    f"Error en base de datos al guardar log de muestreo: {error}")
                if conexion:
                    conexion.close()
                return False
        return False

    @staticmethod
    def guardar_registro(id_employee, date_time, id_punto,
                         chlorine, ph, hardness, sst, temperature):
        """Guarda el log y sus parámetros en una sola transacción."""
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            cursor = conexion.cursor()
            cursor.execute("""
                INSERT INTO agua_inmaculada.sampling_log
                    (id_employee, date_time, id_sampling_point)
                VALUES (%s, %s, %s)
                RETURNING id_sampling_log;
            """, (id_employee, date_time, id_punto))
            id_log = cursor.fetchone()[0]

            cursor.execute("""
                INSERT INTO agua_inmaculada.parameter_measurement
                    (id_sampling_log, chlorine, ph, hardness, sst, temperature)
                VALUES (%s, %s, %s, %s, %s, %s);
            """, (id_log, chlorine, ph, hardness, sst, temperature))

            conexion.commit()
            cursor.close()
            conexion.close()
            return True
        except Exception as error:
            print(f"Error en base de datos al guardar registro: {error}")
            conexion.rollback()
            conexion.close()
            return False

    # Pa la tabla de parámetros

    @staticmethod
    def obtener_parametros(limite=100):
        conexion = crear_conexion()
        if conexion is None:
            return []
        try:
            cursor = conexion.cursor()
            cursor.execute("""
                SELECT l.id_sampling_log, l.id_sampling_point, p.name, l.id_employee,
                       to_char(l.date_time, 'DD/MM/YYYY'),
                       to_char(l.date_time, 'HH24:MI'),
                       m.chlorine, m.ph, m.hardness, m.sst, m.temperature
                FROM agua_inmaculada.sampling_log l
                JOIN agua_inmaculada.sampling_point p
                     ON p.id_sampling_point = l.id_sampling_point
                LEFT JOIN agua_inmaculada.parameter_measurement m
                     ON m.id_sampling_log = l.id_sampling_log
                ORDER BY l.date_time DESC
                LIMIT %s;
            """, (limite,))
            filas = cursor.fetchall()
            cursor.close()
            conexion.close()
            return filas
        except Exception as error:
            print(f"Error en base de datos al obtener parámetros: {error}")
            if conexion:
                conexion.close()
            return []

    @staticmethod
    def actualizar_registro(id_log, date_time, id_punto,
                            chlorine, ph, hardness, sst, temperature):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            cursor = conexion.cursor()
            cursor.execute("""
                UPDATE agua_inmaculada.sampling_log
                SET date_time = %s, id_sampling_point = %s
                WHERE id_sampling_log = %s;
            """, (date_time, id_punto, id_log))
            cursor.execute("""
                UPDATE agua_inmaculada.parameter_measurement
                SET chlorine = %s, ph = %s, hardness = %s, sst = %s, temperature = %s
                WHERE id_sampling_log = %s;
            """, (chlorine, ph, hardness, sst, temperature, id_log))
            conexion.commit()
            cursor.close()
            conexion.close()
            return True
        except Exception as error:
            print(f"Error en base de datos al actualizar registro: {error}")
            conexion.rollback()
            conexion.close()
            return False

    @staticmethod
    def eliminar_registro(id_log):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            cursor = conexion.cursor()
            # primero el hijo y luego el padre
            cursor.execute(
                "DELETE FROM agua_inmaculada.parameter_measurement WHERE id_sampling_log = %s;", (id_log,))
            cursor.execute(
                "DELETE FROM agua_inmaculada.sampling_log WHERE id_sampling_log = %s;", (id_log,))
            conexion.commit()
            cursor.close()
            conexion.close()
            return True
        except Exception as error:
            print(f"Error en base de datos al eliminar registro: {error}")
            conexion.rollback()
            conexion.close()
            return False
