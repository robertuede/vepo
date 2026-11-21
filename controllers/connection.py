import psycopg2
from psycopg2 import OperationalError
from controllers.config import DB_CONFIG


def crear_conexion():
    conexion = None
    try:
        conexion = psycopg2.connect(**DB_CONFIG)
        print("Conexión exitosa a PostgreSQL")
    except OperationalError as e:
        print(f"Ocurrió un error al conectar a la base de datos: {e}")

    return conexion