from models.parametros_model import ParametrosModel


class ParametrosController:

    @staticmethod
    def _parsear_opcional_float(valor, nombre_campo, permitir_negativo=False, minimo=None, maximo=None):
        texto = str(valor if valor is not None else "").strip().replace(",", ".")
        if texto == "":
            return None

        try:
            numero = float(texto)
        except ValueError:
            raise ValueError(f"'{nombre_campo}' debe ser un número válido.")

        if not permitir_negativo and numero < 0:
            raise ValueError(f"'{nombre_campo}' no puede ser negativo.")
        if minimo is not None and numero < minimo:
            raise ValueError(f"'{nombre_campo}' debe ser mayor o igual a {minimo}.")
        if maximo is not None and numero > maximo:
            raise ValueError(f"'{nombre_campo}' debe ser menor o igual a {maximo}.")
        return numero
    @staticmethod
    def _parsear_id_entero(valor, nombre_campo):
        try:
            entero = int(str(valor).strip())
            if entero < 0:
                raise ValueError
            return entero
        except (TypeError, ValueError):
            raise ValueError(f"Selecciona o ingresa un '{nombre_campo}' válido.")
    @staticmethod
    def revisar_normas(cloro, ph, dureza, sst, punto_nombre=""):
        avisos = []
        if cloro is not None and not (0.2 <= cloro <= 1.5):
            avisos.append(f"Cloro ({cloro} mg/L) fuera de rango habitual (0.2 - 1.5 mg/L).")
        if ph is not None and not (6.5 <= ph <= 8.5):
            avisos.append(f"pH ({ph}) fuera de rango (6.5 - 8.5).")
        if dureza is not None and dureza > 500:
            avisos.append(f"Dureza ({dureza} mg/L) excede 500 mg/L.")
        if sst is not None and sst > 5:
            extra = f" en {punto_nombre}" if punto_nombre else ""
            avisos.append(f"SST ({sst} ppm) por encima de 5 ppm{extra}.")
        return avisos

    @classmethod
    def _validar_parametros(cls, chlorine, ph, hardness, sst, temperature):
        cloro_val = cls._parsear_opcional_float(chlorine, "Cloro", permitir_negativo=False)
        ph_val = cls._parsear_opcional_float(ph, "pH", permitir_negativo=False, minimo=0.0, maximo=14.0)
        dureza_val = cls._parsear_opcional_float(hardness, "Dureza", permitir_negativo=False)
        sst_val = cls._parsear_opcional_float(sst, "SST", permitir_negativo=False)
        temp_val = cls._parsear_opcional_float(temperature, "Temperatura", permitir_negativo=True)

        if all(v is None for v in (cloro_val, ph_val, dureza_val, sst_val, temp_val)):
            raise ValueError("Captura al menos un parámetro.")

        return cloro_val, ph_val, dureza_val, sst_val, temp_val

    @staticmethod
    def listar_parametros(limite=100):
        return ParametrosModel.obtener_parametros(limite=limite)

    @classmethod
    def registrar_parametros(cls, id_employee, chlorine, ph, hardness, sst, temperature):
        try:
            emp_id = cls._parsear_id_entero(id_employee, "empleado")
            cloro_val, ph_val, dureza_val, sst_val, temp_val = cls._validar_parametros(
                chlorine, ph, hardness, sst, temperature
            )
        except ValueError as err:
            return False, str(err)

        exito = ParametrosModel.guardar_registro(
            emp_id, cloro_val, ph_val, dureza_val, sst_val, temp_val
        )
        if exito:
            return True, "Parámetros de calidad guardados correctamente."
        return False, "No se pudo guardar el registro en la base de datos."

    @classmethod
    def editar_parametros(cls, id_log, chlorine, ph, hardness, sst, temperature):
        try:
            log_id = cls._parsear_id_entero(id_log, "registro de muestreo")
            cloro_val, ph_val, dureza_val, sst_val, temp_val = cls._validar_parametros(
                chlorine, ph, hardness, sst, temperature
            )
        except ValueError as err:
            return False, str(err)

        exito = ParametrosModel.actualizar_registro(
            log_id, cloro_val, ph_val, dureza_val, sst_val, temp_val
        )
        if exito:
            return True, "Parámetros actualizados correctamente."
        return False, "No se pudo actualizar el registro en la base de datos."

    @classmethod
    def eliminar_parametros(cls, id_log):
        try:
            log_id = cls._parsear_id_entero(id_log, "registro de muestreo")
        except ValueError as err:
            return False, str(err)

        if ParametrosModel.eliminar_registro(log_id):
            return True, "Registro eliminado correctamente."
        return False, "No se pudo eliminar el registro de la base de datos."