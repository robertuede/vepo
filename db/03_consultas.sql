-- =====================================================================
-- 03_consultas.sql · Consultas de negocio · Proyecto VEPO
-- Ejecutar DESPUÉS de 01_ddl.sql y 02_dml.sql.
-- Cada consulta indica el caso de uso (CU) de A08 que atiende y el
-- resultado esperado con los datos de prueba.
-- =====================================================================
SET search_path = agua_inmaculada, public;

-- ---------------------------------------------------------------------
-- Q1 · CU-06 Generar corte quincenal · GROUP BY (ROLLUP)
-- Totales por modalidad y total general de la 1a quincena de octubre.
-- RN-08: ventana + ruta = total general. RN-09: inicio <= fin.
-- El fin del periodo se incluye completo (< fin + 1 día), por eso la
-- venta de las 23:59:59 del día 15 entra y la de las 00:00 del 16 no.
-- Esperado: ruta 5 / 780.00 · ventana 6 / 285.00 · TOTAL GENERAL 11 / 1065.00
-- ---------------------------------------------------------------------
WITH periodo AS (SELECT DATE '2026-10-01' AS ini, DATE '2026-10-15' AS fin)
SELECT COALESCE(s.type, 'TOTAL GENERAL') AS modalidad,
       COUNT(*)                          AS ventas,
       SUM(s.amount)                     AS total
FROM sells s
JOIN periodo p ON s.sold_at >= p.ini AND s.sold_at < p.fin + 1
GROUP BY ROLLUP (s.type)
ORDER BY GROUPING(s.type), s.type;

-- ---------------------------------------------------------------------
-- Q2 · CU-01 Iniciar sesión · JOIN de 4 tablas + consulta PARAMETRIZADA
-- Busca al usuario y regresa el hash para compararlo en la aplicación
-- (ALG-01). El usuario escrito viaja como parámetro $1, nunca pegado
-- al texto de la consulta.
-- Esperado (empleado2): 1 fila · estado activo · rol empleado · hash $2a$10$...
-- ---------------------------------------------------------------------
PREPARE login_lookup(text) AS
SELECT l.id_login, e.id_employee, l.username,
       l.password AS hash, st.name AS estado, r.name AS rol
FROM logeo l
JOIN employee e ON e.id_employee = l.id_employee
JOIN rol      r ON r.id_rol      = e.id_rol
JOIN status  st ON st.id_status  = l.id_status
WHERE l.username = $1;

EXECUTE login_lookup('empleado2');
EXECUTE login_lookup('no_existe');          -- 0 filas: la app muestra "Usuario o contraseña incorrectos"

-- ---------------------------------------------------------------------
-- Q3 · CU-03 Registrar venta de ruta · JOIN de 3 tablas
-- Entregas a domicilio de octubre y quién las capturó (RN-04, RN-06).
-- Esperado: 9 filas (ventas de ruta con id 2,4,7,9,11,14,16,18,20)
-- ---------------------------------------------------------------------
SELECT s.id_sell,
       s.sold_at,
       e.name || ' ' || e.lastname AS capturo,
       s.amount,
       d.address,
       COALESCE(d.reference, '—')  AS referencia
FROM sells s
JOIN employee      e ON e.id_employee = s.id_employee
JOIN sell_delivery d ON d.id_sell     = s.id_sell
WHERE s.type = 'ruta'
  AND s.sold_at >= DATE '2026-10-01' AND s.sold_at < DATE '2026-11-01'
ORDER BY s.sold_at;

-- ---------------------------------------------------------------------
-- Q4 · CU-02 / CU-03 / CU-06 · GROUP BY + HAVING
-- Empleados con 3 o más ventas en octubre, con total y promedio.
-- Esperado: Jorge Salazar 5 / 880.00 / 176.00
--           Ana López     6 / 520.00 /  86.67
--           Luis Ramírez  7 / 325.00 /  46.43
-- (Diego Herrera con 2 ventas y Marcela Torres con 1 quedan fuera por el HAVING)
-- ---------------------------------------------------------------------
SELECT e.id_employee,
       e.name || ' ' || e.lastname AS empleado,
       COUNT(*)                    AS ventas,
       SUM(s.amount)               AS total,
       ROUND(AVG(s.amount), 2)     AS promedio
FROM sells s
JOIN employee e ON e.id_employee = s.id_employee
WHERE s.sold_at >= DATE '2026-10-01' AND s.sold_at < DATE '2026-11-01'
GROUP BY e.id_employee, e.name, e.lastname
HAVING COUNT(*) >= 3
ORDER BY total DESC;

-- ---------------------------------------------------------------------
-- Q5 · CU-02 / CU-03 · SUBCONSULTA correlacionada
-- Ventas de octubre por encima del promedio de SU modalidad
-- (promedio ventana = 50.00, ruta = 161.67).
-- Esperado: 9 filas (id 4,5,6,7,10,14,15,18,19)
-- ---------------------------------------------------------------------
SELECT s.id_sell, s.sold_at, s.type, s.amount,
       (SELECT ROUND(AVG(x.amount), 2)
          FROM sells x
         WHERE x.type = s.type
           AND x.sold_at >= DATE '2026-10-01' AND x.sold_at < DATE '2026-11-01') AS promedio_modalidad
FROM sells s
WHERE s.sold_at >= DATE '2026-10-01' AND s.sold_at < DATE '2026-11-01'
  AND s.amount > (SELECT AVG(x.amount)
                    FROM sells x
                   WHERE x.type = s.type
                     AND x.sold_at >= DATE '2026-10-01' AND x.sold_at < DATE '2026-11-01')
ORDER BY s.sold_at;

-- ---------------------------------------------------------------------
-- Q6 · CU-05 Registrar parámetros de calidad del agua · JOIN de 4 tablas
-- Mediciones fuera de los umbrales de referencia (AJUSTAR con el criterio
-- de la empresa / norma aplicable): cloro > 1.5, pH fuera de 6.5–8.5,
-- dureza > 300, sólidos (sst) > 500, temperatura > 30.
-- Esperado: 4 filas (capturas 5, 6, 7 y 9)
-- ---------------------------------------------------------------------
SELECT l.sampled_at,
       sp.name                      AS punto,
       e.name || ' ' || e.lastname  AS capturo,
       m.chlorine, m.ph, m.hardness, m.sst, m.temperature
FROM parameter_measurement m
JOIN sampling_log   l  ON l.id_sampling_log     = m.id_sampling_log
JOIN sampling_point sp ON sp.id_sampling_point  = m.id_sampling_point
JOIN employee       e  ON e.id_employee         = l.id_employee
WHERE m.chlorine > 1.5
   OR m.ph NOT BETWEEN 6.5 AND 8.5
   OR m.hardness > 300
   OR m.sst > 500
   OR m.temperature > 30
ORDER BY l.sampled_at;

-- ---------------------------------------------------------------------
-- Q7 · CU-06 (corte de un solo día, RF-04) · VISTA
-- Ventas por día y modalidad. Un corte diario es el mismo cálculo con
-- fechaInicio = fechaFin.
-- Esperado (15 al 17 de octubre): 15-oct ruta 1/90.00 · 16-oct ventana 1/35.00 · 17-oct ventana 1/40.00
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW v_ventas_diarias AS
SELECT s.sold_at::date AS dia,
       s.type          AS modalidad,
       COUNT(*)        AS ventas,
       SUM(s.amount)   AS total
FROM sells s
GROUP BY s.sold_at::date, s.type;

SELECT * FROM v_ventas_diarias
WHERE dia BETWEEN DATE '2026-10-15' AND DATE '2026-10-17'
ORDER BY dia, modalidad;

-- ---------------------------------------------------------------------
-- Q8 · CU-02 / CU-03 Registrar venta (ALG-02) · PROCEDIMIENTO ALMACENADO
-- Aplica RN-03 (monto > 0), RN-05 (modalidad), RN-06 (datos de entrega en
-- ruta) y exige empleado activo. Guarda venta y entrega en una sola
-- operación: o se guardan las dos o ninguna.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE sp_registrar_venta(
    IN    p_id_employee integer,
    IN    p_type        varchar,
    IN    p_amount      numeric,
    IN    p_address     varchar DEFAULT NULL,
    IN    p_reference   varchar DEFAULT NULL,
    INOUT p_id_sell     integer DEFAULT NULL)
LANGUAGE plpgsql
SET search_path = agua_inmaculada, public
AS $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM employee
                    WHERE id_employee = p_id_employee AND id_status = 1) THEN
        RAISE EXCEPTION 'Empleado no válido o inactivo';
    END IF;
    IF p_type IS NULL OR p_type NOT IN ('ventana', 'ruta') THEN
        RAISE EXCEPTION 'Modalidad no válida';
    END IF;
    IF p_amount IS NULL OR p_amount <= 0 THEN
        RAISE EXCEPTION 'Monto no válido';
    END IF;
    IF p_type = 'ruta' AND (p_address IS NULL OR btrim(p_address) = '') THEN
        RAISE EXCEPTION 'Venta de ruta: faltan los datos de entrega';
    END IF;

    INSERT INTO sells (id_employee, type, amount)
    VALUES (p_id_employee, p_type, p_amount)
    RETURNING id_sell INTO p_id_sell;

    IF p_type = 'ruta' THEN
        INSERT INTO sell_delivery (id_sell, address, reference)
        VALUES (p_id_sell, p_address, p_reference);
    END IF;
END;
$$;

-- Prueba válida (se deshace con ROLLBACK para no ensuciar los datos de prueba)
BEGIN;
CALL sp_registrar_venta(2, 'ruta', 99.00, 'Calle Demo 1, Col. Centro', NULL, NULL);   -- regresa el id nuevo
SELECT s.id_sell, s.type, s.amount, d.address
FROM sells s LEFT JOIN sell_delivery d ON d.id_sell = s.id_sell
ORDER BY s.id_sell DESC LIMIT 1;                                                      -- ruta, 99.00, Calle Demo 1...
ROLLBACK;

-- Pruebas de error (cada una debe marcar ERROR y no guardar nada)
CALL sp_registrar_venta(2, 'ruta',    99.00, NULL, NULL, NULL);   -- ERROR: Venta de ruta: faltan los datos de entrega
CALL sp_registrar_venta(2, 'ventana', -20,   NULL, NULL, NULL);   -- ERROR: Monto no válido
CALL sp_registrar_venta(5, 'ventana', 45.00, NULL, NULL, NULL);   -- ERROR: Empleado no válido o inactivo (id 5 está inactivo)

-- ---------------------------------------------------------------------
-- Q9 · CU-07 Egresos (RF-07)* · SUBCONSULTAS en el SELECT
-- Ingresos, egresos y balance de octubre.
-- Esperado: ingresos 2055.00 · egresos 660.50 · balance 1394.50
-- *Confirmar que RF-07/CU-07 de la matriz de A08 sea el registro de egresos.
-- ---------------------------------------------------------------------
SELECT t.ini, t.fin, t.ingresos, t.egresos, t.ingresos - t.egresos AS balance
FROM (
    SELECT p.ini, p.fin,
           (SELECT COALESCE(SUM(amount), 0) FROM sells
             WHERE sold_at  >= p.ini AND sold_at  < p.fin + 1) AS ingresos,
           (SELECT COALESCE(SUM(amount), 0) FROM expenditures
             WHERE spent_at >= p.ini AND spent_at < p.fin + 1) AS egresos
    FROM (SELECT DATE '2026-10-01' AS ini, DATE '2026-10-31' AS fin) p
) t;

-- ---------------------------------------------------------------------
-- Q10 · RF-06 Historial con filtros de fecha y modalidad · PARAMETRIZADA
-- Cierra el hueco de RF-06 que A08 dejó sin algoritmo. $3 = NULL → todas.
-- Esperado (ruta, 10 al 17 de octubre): 2 filas, id 11 (empleado4) e id 9 (empleado3)
-- ---------------------------------------------------------------------
PREPARE historial(date, date, text) AS
SELECT s.id_sell, s.sold_at, s.type, s.amount, l.username AS capturo
FROM sells s
LEFT JOIN logeo l ON l.id_employee = s.id_employee
WHERE s.sold_at >= $1 AND s.sold_at < $2 + 1
  AND ($3 IS NULL OR s.type = $3)
ORDER BY s.sold_at DESC;

EXECUTE historial(DATE '2026-10-10', DATE '2026-10-17', 'ruta');
EXECUTE historial(DATE '2026-10-10', DATE '2026-10-17', NULL);     -- sin filtro de modalidad

-- ---------------------------------------------------------------------
-- CU-04 Registrar empleado (alta) · DML en una transacción
-- Empleado + cuenta juntos. RN-02: solo hash. RN-12: usuario único.
-- ---------------------------------------------------------------------
BEGIN;
WITH nuevo AS (
    INSERT INTO employee (name, lastname, birthdate)
    VALUES ('Prueba', 'Registro', DATE '2000-01-01')
    RETURNING id_employee
)
INSERT INTO logeo (id_employee, username, password)
SELECT id_employee, 'empleado13', crypt('Prueba#2026', gen_salt('bf', 10)) FROM nuevo;
SELECT l.username, left(l.password, 7) AS prefijo_hash FROM logeo l WHERE l.username = 'empleado13';
ROLLBACK;

-- Usuario repetido (RN-12): debe marcar ERROR por la restricción UNIQUE
INSERT INTO logeo (id_employee, username, password)
VALUES (10, 'empleado2', crypt('Prueba#2026', gen_salt('bf', 10)));
-- ERROR: duplicate key value violates unique constraint "logeo_username_key"
