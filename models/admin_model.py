from controllers.connection import crear_conexion

ROLES = {"Empleado": 2, "Administrador": 1}
ESTATUS = {"Activo": 1, "Inactivo": 2}


class AdminModel:

    @staticmethod
    def obtener_usuarios():
        conexion = crear_conexion()
        if conexion is None:
            return []
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute("""
                        SELECT e.id_employee, lg.username,
                               e.name, e.name2, e.lastname, e.lastname2, e.birthdate,
                               a.street, a.zip, a.int_number, a.ext_number,
                               c.email, c.cellphone, c.telephone,
                               er.id_rol, e.id_status
                        FROM agua_inmaculada.employee e
                        LEFT JOIN agua_inmaculada.logeo lg ON lg.id_employee = e.id_employee
                        LEFT JOIN agua_inmaculada.employee_address a ON a.id_employee = e.id_employee
                        LEFT JOIN agua_inmaculada.employee_contact c ON c.id_employee = e.id_employee
                        LEFT JOIN agua_inmaculada.employee_rol er ON er.id_employee = e.id_employee
                        ORDER BY e.id_employee;
                    """)
                    return cursor.fetchall()
        except Exception as error:
            print(f"Error en base de datos al obtener usuarios: {error}")
            return []
        finally:
            conexion.close()

    @staticmethod
    def username_existe(username):
        conexion = crear_conexion()
        if conexion is None:
            return True
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        "SELECT 1 FROM agua_inmaculada.logeo WHERE username = %s;",
                        (username,),
                    )
                    return cursor.fetchone() is not None
        except Exception as error:
            print(f"Error en base de datos al validar usuario: {error}")
            return True
        finally:
            conexion.close()

    @staticmethod
    def _registrar_log(cursor, username, id_status, id_rol):
        cursor.execute(
            "SELECT id_login FROM agua_inmaculada.logeo WHERE username = %s;",
            (username,),
        )
        fila = cursor.fetchone()
        if fila:
            cursor.execute(
                """
                INSERT INTO agua_inmaculada.log (id_login, username, id_status, id_rol, date_modification)
                VALUES (%s, %s, %s, %s, NOW());
                """,
                (fila[0], username, id_status, id_rol),
            )

    @staticmethod
    def _actualizar_o_insertar(cursor, tabla, id_employee, columnas, valores):
        sets = ", ".join(f"{c} = %s" for c in columnas)
        cursor.execute(
            f"UPDATE agua_inmaculada.{tabla} SET {sets} WHERE id_employee = %s;",
            (*valores, id_employee),
        )
        if cursor.rowcount == 0:
            cols = ", ".join(["id_employee"] + columnas)
            marcas = ", ".join(["%s"] * (len(columnas) + 1))
            cursor.execute(
                f"INSERT INTO agua_inmaculada.{tabla} ({cols}) VALUES ({marcas});",
                (id_employee, *valores),
            )

    @staticmethod
    def crear_usuario(d):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.employee
                            (id_status, name, name2, lastname, lastname2, birthdate)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        RETURNING id_employee;
                        """,
                        (
                            d["id_status"],
                            d["name"],
                            d["name2"],
                            d["lastname"],
                            d["lastname2"],
                            d["birthdate"],
                        ),
                    )
                    id_emp = cursor.fetchone()[0]

                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.employee_address
                            (id_employee, street, zip, int_number, ext_number)
                        VALUES (%s, %s, %s, %s, %s);
                        """,
                        (id_emp, d["street"], d["zip"], d["int_number"], d["ext_number"]),
                    )

                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.employee_contact
                            (id_employee, email, cellphone, telephone)
                        VALUES (%s, %s, %s, %s);
                        """,
                        (id_emp, d["email"], d["cellphone"], d["telephone"]),
                    )

                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.employee_rol (id_employee, id_rol)
                        VALUES (%s, %s);
                        """,
                        (id_emp, d["id_rol"]),
                    )

                    cursor.execute(
                        """
                        INSERT INTO agua_inmaculada.logeo (username, id_status, id_employee, password)
                        VALUES (%s, %s, %s, %s);
                        """,
                        (d["username"], d["id_status"], id_emp, d["password"]),
                    )

                    AdminModel._registrar_log(
                        cursor, d["username"], d["id_status"], d["id_rol"]
                    )
            return True
        except Exception as error:
            print(f"Error en base de datos al crear usuario: {error}")
            return False
        finally:
            conexion.close()

    @staticmethod
    def actualizar_usuario(id_emp, d):
        conexion = crear_conexion()
        if conexion is None:
            return False
        try:
            with conexion:
                with conexion.cursor() as cursor:
                    cursor.execute(
                        """
                        UPDATE agua_inmaculada.employee
                        SET id_status = %s, name = %s, name2 = %s, lastname = %s,
                            lastname2 = %s, birthdate = %s
                        WHERE id_employee = %s;
                        """,
                        (
                            d["id_status"],
                            d["name"],
                            d["name2"],
                            d["lastname"],
                            d["lastname2"],
                            d["birthdate"],
                            id_emp,
                        ),
                    )

                    AdminModel._actualizar_o_insertar(
                        cursor,
                        "employee_address",
                        id_emp,
                        ["street", "zip", "int_number", "ext_number"],
                        [d["street"], d["zip"], d["int_number"], d["ext_number"]],
                    )
                    AdminModel._actualizar_o_insertar(
                        cursor,
                        "employee_contact",
                        id_emp,
                        ["email", "cellphone", "telephone"],
                        [d["email"], d["cellphone"], d["telephone"]],
                    )
                    AdminModel._actualizar_o_insertar(
                        cursor, "employee_rol", id_emp, ["id_rol"], [d["id_rol"]]
                    )

                    if d["password"] is not None:
                        cursor.execute(
                            """
                            UPDATE agua_inmaculada.logeo SET id_status = %s, password = %s
                            WHERE username = %s;
                            """,
                            (d["id_status"], d["password"], d["username"]),
                        )
                    else:
                        cursor.execute(
                            """
                            UPDATE agua_inmaculada.logeo SET id_status = %s
                            WHERE username = %s;
                            """,
                            (d["id_status"], d["username"]),
                        )

                    AdminModel._registrar_log(
                        cursor, d["username"], d["id_status"], d["id_rol"]
                    )
            return True
        except Exception as error:
            print(f"Error en base de datos al actualizar usuario: {error}")
            return False
        finally:
            conexion.close()