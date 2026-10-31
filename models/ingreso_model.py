from controllers.connection import crear_conexion

class IngresoModel:
    @staticmethod
    def guardar(fecha, tipo_venta, cantidad):
        conexion = crear_conexion()
        if conexion is not None:
            try:
                cursor = conexion.cursor()
                query = """
                    INSERT INTO ingresos (fecha, tipo_venta, cantidad) 
                    VALUES (%s, %s, %s);
                """
                cursor.execute(query, (fecha, tipo_venta, cantidad))
                conexion.commit()
                cursor.close()
                conexion.close()
                return True
            except Exception as error:
                print(f"Error en base de datos: {error}")
                if conexion:
                    conexion.close()
                return False
        return False