from datetime import date, datetime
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

    @classmethod

    def guardar_corte(cls, datos_corte, id_employee=None, nombre_usuario=None):
        if not datos_corte:
            return False, "Primero calcula un corte quincenal antes de guardarlo."

        emp_id = id_employee
        if not emp_id and nombre_usuario:
            emp_id = IngresoModel.obtener_id_employee_por_username(nombre_usuario)

        try:
            emp_id = int(emp_id)
        except (TypeError, ValueError):
            emp_id = 0

        if emp_id <= 0:
            return False, "No se pudo identificar un empleado válido para registrar el corte."

        fecha_captura_sql = date.today().strftime("%Y-%m-%d")
        fecha_inicio_sql = datos_corte["fecha_inicio"].strftime("%Y-%m-%d")
        fecha_fin_sql = datos_corte["fecha_fin"].strftime("%Y-%m-%d")
        monto = float(datos_corte.get("total", 0.0))

        if CorteQuincenalModel.guardar_corte(
            emp_id, fecha_captura_sql, fecha_inicio_sql, fecha_fin_sql, monto
        ):
            return True, f"Corte guardado por empleado ID {emp_id} el {date.today().strftime('%d/%m/%Y')}."
        return False, "No se pudo guardar el corte quincenal en la base de datos."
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