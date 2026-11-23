from datetime import date, datetime
from models.egreso_model import EgresoModel

class EgresoController:

    @staticmethod
    def _formatear_fecha_display(valor_fecha):
        """Convierte date/datetime/str a dd/mm/aaaa para mostrar en la vista."""
        if isinstance(valor_fecha, datetime):
            return valor_fecha.strftime("%d/%m/%Y")
        if isinstance(valor_fecha, date):
            return valor_fecha.strftime("%d/%m/%Y")

        texto = str(valor_fecha or "").strip()
        for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
            try:
                return datetime.strptime(texto, fmt).strftime("%d/%m/%Y")
            except ValueError:
                continue
        return texto

    @staticmethod
    def parsear_fecha_edicion(valor_fecha):
        """Devuelve (ok, date_obj, error_msg) para cargar DateEntry al editar."""
        if isinstance(valor_fecha, datetime):
            return True, valor_fecha.date(), ""
        if isinstance(valor_fecha, date):
            return True, valor_fecha, ""

        texto = str(valor_fecha or "").strip()
        for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
            try:
                return True, datetime.strptime(texto, fmt).date(), ""
            except ValueError:
                continue
        return False, None, f"No se pudo interpretar la fecha '{texto}'."

    @classmethod
    def _validar_datos(cls, fecha_str, reason, cantidad_str):
        razon_limpia = (reason or "").strip()
        if not razon_limpia:
            return False, "Ingresa la razón del egreso.", None

        fecha_limpia = (fecha_str or "").strip()
        try:
            fecha_sql = datetime.strptime(fecha_limpia, "%d/%m/%Y").strftime("%Y-%m-%d")
        except ValueError:
            return False, "Formato de fecha inválido. Usa dd/mm/aaaa.", None

        cantidad_limpia = str(cantidad_str or "").strip().replace(",", ".")
        if not cantidad_limpia:
            return False, "El campo de cantidad no puede estar vacío.", None

        try:
            cantidad = float(cantidad_limpia)
            if cantidad <= 0:
                return False, "La cantidad debe ser mayor a cero.", None
        except ValueError:
            return False, "La cantidad ingresada debe ser un número válido.", None

        return True, "", (fecha_sql, razon_limpia, cantidad)

    @classmethod
    def listar_egresos(cls):
        """Retorna tuplas (id_egreso, id_employee, fecha_fmt, reason, cantidad)."""
        filas = EgresoModel.get_expenditures()
        resultado = []
        for fila in filas:
            id_egreso, id_employee, fecha_val, reason, cantidad = fila
            fecha_fmt = cls._formatear_fecha_display(fecha_val)
            resultado.append((id_egreso, id_employee, fecha_fmt, reason, cantidad))
        return resultado

    @classmethod
    def registrar(cls, nombre_usuario, fecha_str, reason, cantidad_str, id_employee=None):
        ok, msg_error, datos = cls._validar_datos(fecha_str, reason, cantidad_str)
        if not ok:
            return False, msg_error

        fecha_sql, razon_limpia, cantidad = datos

        emp_id = id_employee
        if emp_id is None:
            if not nombre_usuario:
                return False, "No hay un usuario activo en la sesión."
            emp_id = EgresoModel.obtener_id_employee_por_username(nombre_usuario)
            if emp_id is None:
                return False, f"No se encontró un empleado para el usuario '{nombre_usuario}'."

        if EgresoModel.guardar(emp_id, fecha_sql, razon_limpia, cantidad):
            return True, "Egreso registrado correctamente."
        return False, "No se pudo guardar el egreso en la base de datos."

    @classmethod
    def actualizar(cls, id_egreso, fecha_str, reason, cantidad_str):
        ok, msg_error, datos = cls._validar_datos(fecha_str, reason, cantidad_str)
        if not ok:
            return False, msg_error

        fecha_sql, razon_limpia, cantidad = datos

        if EgresoModel.actualizar(id_egreso, fecha_sql, razon_limpia, cantidad):
            return True, "Egreso actualizado correctamente."
        return False, "No se pudo actualizar el egreso en la base de datos."

    @staticmethod
    def eliminar(id_egreso):
        if EgresoModel.eliminar(id_egreso):
            return True, "Egreso eliminado correctamente."
        return False, "No se pudo eliminar el egreso de la base de datos."