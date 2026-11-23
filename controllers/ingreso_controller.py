from datetime import datetime
from models.ingreso_model import IngresoModel
from datetime import datetime, date
import calendar

class IngresoController:

    @staticmethod
    def _validar_datos_ingreso(fecha_str, tipo_venta, cantidad_str):
        tipo_limpio = (tipo_venta or "").strip()
        if not tipo_limpio:
            return False, "Selecciona o ingresa un tipo de venta.", None

        if not (cantidad_str or "").strip():
            return False, "El campo de cantidad no puede estar vacío.", None

        try:
            cantidad = float(str(cantidad_str).replace(",", ".").strip())
            if cantidad <= 0:
                return False, "La cantidad debe ser mayor a cero.", None
        except ValueError:
            return False, "La cantidad ingresada debe ser un número válido.", None

        try:
            fecha_sql = datetime.strptime(
                (fecha_str or "").strip(), "%d/%m/%Y"
            ).strftime("%Y-%m-%d")
        except ValueError:
            return False, "Formato de fecha inválido. Usa dd/mm/aaaa.", None

        return True, "", (fecha_sql, tipo_limpio, cantidad)

    @classmethod
    def registrar(cls, username, fecha_str, tipo_venta, cantidad_str):
        if not username:
            return False, "No hay un usuario activo en la sesión."

        valido, mensaje_error, datos = cls._validar_datos_ingreso(
            fecha_str, tipo_venta, cantidad_str
        )
        if not valido:
            return False, mensaje_error

        fecha_sql, tipo_limpio, cantidad = datos

        id_employee = IngresoModel.obtener_id_employee_por_username(username)
        if id_employee is None:
            return False, f"No se encontró un empleado asociado al usuario '{username}'."

        exito = IngresoModel.guardar(id_employee, fecha_sql, tipo_limpio, cantidad)
        if exito:
            return True, f"Ingreso de {tipo_limpio} registrado correctamente."
        return False, "No se pudo guardar el registro en la base de datos."

    @classmethod
    def actualizar(cls, id_sell, fecha_str, tipo_venta, cantidad_str):
        if not id_sell:
            return False, "No se especificó el registro a actualizar."

        valido, mensaje_error, datos = cls._validar_datos_ingreso(
            fecha_str, tipo_venta, cantidad_str
        )
        if not valido:
            return False, mensaje_error

        fecha_sql, tipo_limpio, cantidad = datos

        exito = IngresoModel.actualizar(id_sell, fecha_sql, tipo_limpio, cantidad)
        if exito:
            return True, f"Ingreso de {tipo_limpio} actualizado correctamente."
        return False, "No se pudo actualizar el registro en la base de datos."

    @staticmethod
    def eliminar(id_sell):
        if not id_sell:
            return False, "No se especificó el registro a eliminar."

        if IngresoModel.eliminar(id_sell):
            return True, "Registro eliminado correctamente."
        return False, "No se pudo eliminar el registro de la base de datos."
    @staticmethod
    def parsear_fecha_edicion(fecha):
        if isinstance(fecha, datetime):
            return True, fecha.date(), ""
        if isinstance(fecha, date):
            return True, fecha, ""

        fecha_str = str(fecha or "").strip()
        for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
            try:
                return True, datetime.strptime(fecha_str, fmt).date(), ""
            except ValueError:
                continue

        return False, None, f"Formato de fecha no reconocido: {fecha}"
    @staticmethod
    def calcular_corte_quincenal(anio, mes, quincena):
        """
        quincena: 1 (días 1..15) o 2 (días 16..último día del mes).
        Retorna un dict con etiqueta, total, desglose por tipo y filas.
        """
        ultimo_dia = calendar.monthrange(anio, mes)[1]
        if quincena == 1:
            f_inicio = date(anio, mes, 1)
            f_fin = date(anio, mes, 15)
            etiqueta = f"1.ª Quincena ({f_inicio.strftime('%d/%m/%Y')} - {f_fin.strftime('%d/%m/%Y')})"
        else:
            f_inicio = date(anio, mes, 16)
            f_fin = date(anio, mes, ultimo_dia)
            etiqueta = f"2.ª Quincena ({f_inicio.strftime('%d/%m/%Y')} - {f_fin.strftime('%d/%m/%Y')})"

        filas = IngresoModel.obtener_por_rango_fechas(
            f_inicio.strftime("%Y-%m-%d"),
            f_fin.strftime("%Y-%m-%d"),
        )

        totales_tipo = {"Ventana": 0.0, "Ruta": 0.0, "Garrafones": 0.0}
        total_general = 0.0

        for _id_sell, _id_emp, _fecha, tipo, monto in filas:
            valor = float(monto or 0)
            total_general += valor
            tipo_str = str(tipo or "")
            if tipo_str in totales_tipo:
                totales_tipo[tipo_str] += valor
            else:
                totales_tipo[tipo_str] = totales_tipo.get(tipo_str, 0.0) + valor

        return {
            "etiqueta": etiqueta,
            "total": total_general,
            "por_tipo": totales_tipo,
            "cantidad_registros": len(filas),
        }
    