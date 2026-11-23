import csv
import os
import shutil
import subprocess
from datetime import datetime
from models.ingreso_model import IngresoModel
from models.egreso_model import EgresoModel
from controllers.connection import crear_conexion

try:
    import openpyxl
except ImportError:
    openpyxl = None


class ExportController:

    @staticmethod
    def _obtener_parametros_pg():
        """Obtiene parámetros de conexión desde variables de entorno o defaults locales."""
        return {
            "host": os.getenv("PGHOST", "localhost"),
            "port": os.getenv("PGPORT", "5432"),
            "dbname": os.getenv("PGDATABASE", "vepo"),
            "user": os.getenv("PGUSER", "postgres"),
            "password": os.getenv("PGPASSWORD", ""),
        }

    @staticmethod
    def _buscar_pg_dump():
        ruta_path = shutil.which("pg_dump")
        if ruta_path:
            return ruta_path

        # Ruta común en Postgres.app en macOS
        postgres_app_dir = "/Applications/Postgres.app/Contents/Versions"
        if os.path.isdir(postgres_app_dir):
            versiones = sorted(os.listdir(postgres_app_dir), reverse=True)
            for ver in versiones:
                candidato = os.path.join(postgres_app_dir, ver, "bin", "pg_dump")
                if os.path.isfile(candidato) and os.access(candidato, os.X_OK):
                    return candidato
        return None

    @classmethod
    def exportar_plain_sql(cls, ruta_archivo):
        """Genera un respaldo SQL en formato plain (-F p) compatible con psql."""
        if not ruta_archivo:
            return False, "No se seleccionó una ruta de destino."

        if not ruta_archivo.lower().endswith(".sql"):
            ruta_archivo += ".sql"

        carpeta = os.path.dirname(ruta_archivo)
        if carpeta and not os.path.exists(carpeta):
            os.makedirs(carpeta, exist_ok=True)

        pg_dump_bin = cls._buscar_pg_dump()
        if not pg_dump_bin:
            return (
                False,
                "No se encontró 'pg_dump'. Instala PostgreSQL client tools o agrega su ruta al PATH.",
            )

        cfg = cls._obtener_parametros_pg()
        env = os.environ.copy()
        if cfg["password"]:
            env["PGPASSWORD"] = cfg["password"]

        comando = [
            pg_dump_bin,
            "--verbose",
            "--no-owner",
            "--no-privileges",
            f"--host={cfg['host']}",
            f"--port={cfg['port']}",
            f"--username={cfg['user']}",
            "--format=p",
            "--file",
            ruta_archivo,
            cfg["dbname"],
        ]

        try:
            proceso = subprocess.run(
                comando,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
            if proceso.returncode != 0:
                detalle = (proceso.stderr or proceso.stdout or "").strip()
                return False, f"Error al exportar Plain SQL:\n{detalle}"
            return True, f"Respaldo Plain SQL guardado en:\n{ruta_archivo}"
        except Exception as error:
            return False, f"Error inesperado al ejecutar pg_dump: {error}"

    @staticmethod
    def _obtener_datos_esquema():
        """Obtiene todas las tablas y filas del esquema agua_inmaculada."""
        conexion = crear_conexion()
        if conexion is None:
            return None, "No se pudo conectar a la base de datos."

        tablas_data = {}
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT table_name
                        FROM information_schema.tables
                        WHERE table_schema = 'agua_inmaculada'
                          AND table_type = 'BASE TABLE'
                        ORDER BY table_name;
                        """
                    )
                    tablas = [fila[0] for fila in cursor.fetchall()]

                    for tabla in tablas:
                        cursor.execute(
                            f'SELECT * FROM agua_inmaculada."{tabla}";'
                        )
                        columnas = [desc[0] for desc in cursor.description]
                        filas = cursor.fetchall()
                        tablas_data[tabla] = (columnas, filas)

            return tablas_data, ""
        except Exception as error:
            # Respaldo de emergencia si information_schema no está disponible
            try:
                ventas = IngresoModel.get_sells()
                egresos = EgresoModel.get_expenditures()
                return {
                    "sells": (["id_sell", "id_employee", "date", "type", "amount"], ventas),
                    "expenditures": (
                        ["id_expenditures", "id_employee", "date", "reason", "amount"],
                        egresos,
                    ),
                }, ""
            except Exception:
                return None, f"Error al leer datos para Excel: {error}"
        finally:
            conexion.close()

    @classmethod
    def exportar_excel(cls, ruta_archivo):
        """Exporta las tablas a Excel (.xlsx) si openpyxl está disponible, o a .csv."""
        if not ruta_archivo:
            return False, "No se seleccionó una ruta de destino."

        datos, err = cls._obtener_datos_esquema()
        if datos is None:
            return False, err

        carpeta = os.path.dirname(ruta_archivo)
        if carpeta and not os.path.exists(carpeta):
            os.makedirs(carpeta, exist_ok=True)

        if openpyxl is not None:
            if not ruta_archivo.lower().endswith(".xlsx"):
                ruta_archivo += ".xlsx"
            try:
                wb = openpyxl.Workbook()
                primera_hoja = True

                for nombre_tabla, (columnas, filas) in datos.items():
                    if primera_hoja:
                        ws = wb.active
                        ws.title = nombre_tabla[:31]
                        primera_hoja = False
                    else:
                        ws = wb.create_sheet(title=nombre_tabla[:31])

                    ws.append(columnas)
                    for fila in filas:
                        ws.append(
                            [
                                valor.isoformat()
                                if hasattr(valor, "isoformat")
                                else valor
                                for valor in fila
                            ]
                        )

                wb.save(ruta_archivo)
                return True, f"Respaldo Excel guardado en:\n{ruta_archivo}"
            except Exception as error:
                return False, f"Error al generar el archivo Excel: {error}"

        # Respaldo en CSV si openpyxl no está instalado
        base, _ = os.path.splitext(ruta_archivo)
        ruta_csv = f"{base}.csv"
        try:
            with open(ruta_csv, "w", newline="", encoding="utf-8-sig") as f:
                writer = csv.writer(f)
                writer.writerow(["Exportado", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
                for nombre_tabla, (columnas, filas) in datos.items():
                    writer.writerow([])
                    writer.writerow([f"TABLA: {nombre_tabla}"])
                    writer.writerow(columnas)
                    for fila in filas:
                        writer.writerow(fila)
            return (
                True,
                f"'openpyxl' no está instalado; se guardó como CSV compatible con Excel en:\n{ruta_csv}",
            )
        except Exception as error:
            return False, f"Error al exportar archivo: {error}"