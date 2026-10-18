from psycopg2.extras import RealDictCursor
from controllers.connection import crear_conexion


class User:

    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.conn = crear_conexion()

    def auth(self):
        if not self.conn:
            print("No se pudo establecer la conexión.")
            return None

        query = """
            SELECT id_employee, username, password 
            FROM agua_inmaculada.logeo
            WHERE username = %s AND password = %s;
        """
        params = (self.username, self.password)

        try:
            # RealDictCursor convierte los resultados en diccionarios (ej. datos['name'])
            with self.conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(query, params)
                resultados = cursor.fetchall()

                if resultados:
                    return resultados[0]  # Retorna el usuario encontrado
                return None
        except Exception as error:
            print(f"Error en la consulta de autenticación: {error}")
            return None
        finally:
            self.conn.close()
