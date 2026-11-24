import calendar
from datetime import date, datetime
from controllers.connection import crear_conexion
from models.corte_quincenal_model import CorteQuincenalModel
from models.ingreso_model import IngresoModel


class CorteQuincenalController:

    @staticmethod
    def _formatear_fecha(valor):
        if isinstance(valor, datetime):
            return valor.strftime("%d/%m/%Y")
        if isinstance(valor, date):
            return valor.strftime("%d/%m/%Y")
        texto = str(valor or "").strip()
        for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
            try:
                return datetime.strptime(texto, fmt).strftime("%d/%m/%Y")
            except ValueError:
                continue
        return texto

    @staticmethod
    def _parsear_fecha_registro(fecha_str):
        """Convierte fecha en formato dd/mm/aaaa (o yyyy-mm-dd) a date."""
        if isinstance(fecha_str, date) and not isinstance(fecha_str, datetime):
            return fecha_str
        texto = str(fecha_str or "").strip()
        if not texto:
            return date.today()
        for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
            try:
                return datetime.strptime(texto, fmt).date()
            except ValueError:
                continue
        raise ValueError("Formato de fecha inválido. Usa dd/mm/aaaa.")

    @staticmethod
    def _resolver_id_empleado(id_employee=None, nombre_usuario=None):
        """Resuelve un id_employee sin restringir por rol."""
        candidatos = []
        if id_employee is not None:
            candidatos.append(id_employee)

        if nombre_usuario:
            emp_por_user = IngresoModel.obtener_id_employee_por_username(nombre_usuario)
            if emp_por_user is not None:
                candidatos.append(emp_por_user)

        for cand in candidatos:
            try:
                val = int(cand)
                if val > 0:
                    return val
            except (TypeError, ValueError):
                continue

        # Respaldo: buscar algún id_employee existente en employee o logeo
        conexion = crear_conexion()
        if conexion is not None:
            try:
                with conexion:
                    with conexion.cursor() as cursor:
                        for consulta in (
                            "SELECT id_employee FROM agua_inmaculada.employee WHERE id_employee IS NOT NULL ORDER BY id_employee ASC LIMIT 1;",
                            "SELECT id_employee FROM agua_inmaculada.logeo WHERE id_employee IS NOT NULL ORDER BY id_employee ASC LIMIT 1;",
                        ):
                            cursor.execute(consulta)
                            fila = cursor.fetchone()
                            if fila and fila[0] is not None:
                                return int(fila[0])
            except Exception as error:
                print(f"Aviso al buscar empleado de respaldo: {error}")
            finally:
                conexion.close()

        return 0

    @staticmethod
    def _resolver_rango_quincena(datos_corte):
        """Obtiene (f_inicio, f_fin) como objetos date a partir de datos_corte."""
        f_inicio = datos_corte.get("fecha_inicio")
        f_fin = datos_corte.get("fecha_fin")

        if isinstance(f_inicio, datetime):
            f_inicio = f_inicio.date()
        if isinstance(f_fin, datetime):
            f_fin = f_fin.date()

        if isinstance(f_inicio, date) and isinstance(f_fin, date):
            return f_inicio, f_fin

        anio = int(datos_corte.get("anio", date.today().year))
        mes = int(datos_corte.get("mes", date.today().month))
        quincena = int(datos_corte.get("quincena", 1))
        ultimo_dia = calendar.monthrange(anio, mes)[1]

        if quincena == 1:
            return date(anio, mes, 1), date(anio, mes, 15)
        return date(anio, mes, 16), date(anio, mes, ultimo_dia)

    @classmethod
    def guardar_corte(
        cls,
        datos_corte,
        id_employee=None,
        nombre_usuario=None,
        fecha_registro=None,
    ):
        if not datos_corte:
            return False, "Primero calcula un corte quincenal antes de guardarlo."

        try:
            fecha_corte_dt = cls._parsear_fecha_registro(fecha_registro)
        except ValueError as err:
            return False, str(err)

        emp_id = cls._resolver_id_empleado(
            id_employee=id_employee, nombre_usuario=nombre_usuario
        )

        f_inicio, f_fin = cls._resolver_rango_quincena(datos_corte)
        fecha_corte_sql = fecha_corte_dt.strftime("%Y-%m-%d")
        fecha_inicio_sql = f_inicio.strftime("%Y-%m-%d")
        fecha_fin_sql = f_fin.strftime("%Y-%m-%d")
        monto = float(datos_corte.get("total", 0.0))

        ok, detalle = CorteQuincenalModel.guardar_corte(
            emp_id, fecha_corte_sql, fecha_inicio_sql, fecha_fin_sql, monto
        )
        if ok:
            return (
                True,
                f"Corte guardado con fecha {fecha_corte_dt.strftime('%d/%m/%Y')} (Empleado ID: {emp_id}).",
            )
        return False, f"No se pudo guardar en la base de datos:\n{detalle}"

    @classmethod
    def listar_cortes(cls):
        filas = CorteQuincenalModel.obtener_cortes()
        resultado = []
        for id_corte, id_emp, f_corte, f_ini, f_fin, monto in filas:
            resultado.append(
                (
                    id_corte,
                    id_emp,
                    cls._formatear_fecha(f_corte),
                    cls._formatear_fecha(f_ini),
                    cls._formatear_fecha(f_fin),
                    f"${float(monto or 0):,.2f}",
                )
            )
        return resultado