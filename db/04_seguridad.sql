-- =====================================================================
-- 04_seguridad.sql · Seguridad de los datos · Proyecto VEPO
-- Ejecutar como superusuario (postgres) DESPUÉS de 01, 02 y 03.
-- IMPORTANTE: cambiar las contraseñas de ejemplo antes de usar en la
-- sucursal y guardarlas en el archivo de configuración (.env) fuera del
-- repositorio; nunca subirlas a Git.
-- =====================================================================

SET search_path = agua_inmaculada, public;

-- 1) Roles: la aplicación NUNCA usa postgres ni el dueño del esquema ---
DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'app_vepo') THEN
        CREATE ROLE app_vepo LOGIN PASSWORD 'CAMBIAR_app_vepo_2026';
    END IF;
    IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'respaldo_vepo') THEN
        CREATE ROLE respaldo_vepo LOGIN PASSWORD 'CAMBIAR_respaldo_2026';
    END IF;
END $$;

-- 2) Cerrar lo que PUBLIC trae por defecto ----------------------------
REVOKE ALL ON SCHEMA agua_inmaculada FROM PUBLIC;
REVOKE ALL ON ALL TABLES    IN SCHEMA agua_inmaculada FROM PUBLIC;
REVOKE ALL ON ALL ROUTINES  IN SCHEMA agua_inmaculada FROM PUBLIC;

-- 3) app_vepo: privilegios mínimos (SELECT / INSERT / UPDATE, sin DELETE ni DDL)
GRANT USAGE ON SCHEMA agua_inmaculada TO app_vepo;

GRANT SELECT                          ON status, rol, sampling_point              TO app_vepo;
GRANT SELECT, INSERT, UPDATE          ON employee, employee_address, employee_contact,
                                         logeo, sells, sell_delivery, expenditures,
                                         closings_cash, sampling_log,
                                         parameter_measurement                    TO app_vepo;
GRANT SELECT, INSERT                  ON log                                      TO app_vepo;   -- la bitácora no se edita
GRANT SELECT                          ON v_ventas_diarias                         TO app_vepo;
GRANT EXECUTE ON PROCEDURE sp_registrar_venta(integer, varchar, numeric, varchar, varchar, integer) TO app_vepo;
-- Los puntos de muestreo y los catálogos los administra el Responsable con un usuario aparte
-- (o por script); la app solo los consulta.
-- Las columnas IDENTITY no necesitan permiso extra sobre secuencias.

-- 4) respaldo_vepo: solo lectura, para pg_dump ------------------------
GRANT USAGE ON SCHEMA agua_inmaculada TO respaldo_vepo;
GRANT SELECT ON ALL TABLES IN SCHEMA agua_inmaculada TO respaldo_vepo;

-- 5) Hash de contraseñas ----------------------------------------------
-- La aplicación calcula el hash bcrypt (costo 12) ANTES de guardar y lo compara al iniciar sesión.
-- Para pruebas, la BD puede verificar con pgcrypto (misma familia bcrypt):
--   SELECT crypt('Prueba#2026', password) = password AS correcta
--   FROM agua_inmaculada.logeo WHERE username = 'empleado2';        -- true
--   SELECT crypt('otra_clave',  password) = password AS correcta
--   FROM agua_inmaculada.logeo WHERE username = 'empleado2';        -- false
-- La restricción CHECK de logeo.password rechaza cualquier valor que no tenga forma de hash bcrypt.

-- 6) Pruebas de privilegios (ejecutar una por una; todas deben fallar) --
-- SET ROLE app_vepo;
--   DELETE FROM agua_inmaculada.sells;                          -- ERROR: permission denied for table sells
--   DROP TABLE agua_inmaculada.sells;                           -- ERROR: must be owner of table sells
--   UPDATE agua_inmaculada.log SET username = 'x';              -- ERROR: permission denied for table log
--   INSERT INTO agua_inmaculada.logeo (id_employee, username, password)
--   VALUES (10, 'intruso', 'admin123');                         -- ERROR: viola logeo_password_check (texto plano)
-- RESET ROLE;
-- Pruebas que SÍ deben funcionar:
-- SET ROLE app_vepo;
--   SELECT count(*) FROM agua_inmaculada.sells;                 -- 26
-- RESET ROLE;

-- 7) Respaldo (se ejecuta desde la terminal del servidor, no en SQL) --
-- Diario:   pg_dump -U respaldo_vepo -h localhost -d vepo -n agua_inmaculada -Fc \
--                   -f /respaldos/vepo_$(date +%F).dump
-- Restaurar prueba mensual en una base vacía:
--           pg_restore -U postgres -d vepo_prueba --clean --if-exists /respaldos/vepo_AAAA-MM-DD.dump
