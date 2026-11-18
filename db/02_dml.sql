-- =====================================================================
-- 02_dml.sql · Datos de prueba (ficticios y anónimos) · Proyecto VEPO
-- Ejecutar DESPUÉS de 01_ddl.sql.  Todas las cuentas de prueba usan la
-- contraseña 'Prueba#2026', guardada como hash bcrypt (pgcrypto), nunca en texto.
-- Casos límite incluidos (se marcan con -- LÍMITE).
-- =====================================================================
SET client_encoding = 'UTF8';
SET search_path = agua_inmaculada, public;

INSERT INTO status (id_status, name) VALUES (1,'activo'), (2,'inactivo');
INSERT INTO rol    (id_rol,    name) VALUES (1,'empleado'), (2,'responsable');

-- Empleados (id 1..12 por ser IDENTITY en un esquema nuevo)
INSERT INTO employee (id_status, id_rol, name, name2, lastname, lastname2, birthdate) VALUES
  (1,2,'Marcela',NULL,'Torres','Beltrán',DATE '1984-03-12'),
  (1,1,'Luis','Fernando','Ramírez','Soto',DATE '1999-07-21'),
  (1,1,'Ana','María','López','Pérez',DATE '2001-01-30'),
  (1,1,'Jorge',NULL,'Salazar',NULL,DATE '1995-11-05'),
  (2,1,'Paola',NULL,'Núñez','Ibarra',DATE '2000-05-17'),
  (1,1,'Diego','Alberto','Herrera','Cruz',DATE '2003-09-09'),
  (1,1,'Karla',NULL,'Mendoza','Rivas',DATE '1998-02-14'),
  (1,1,'Raúl',NULL,'Campos','Ortega',DATE '1990-12-01'),
  (1,1,'Sofía','Elena','Vargas','Luna',DATE '2002-04-25'),
  (1,1,'Emilio',NULL,'Duarte','Salas',DATE '1997-08-08'),
  (1,2,'Valeria',NULL,'Chávez','Mora',DATE '1993-06-19'),
  (1,1,'Hugo',NULL,'Medina','Ríos',DATE '2004-10-02');
-- LÍMITE: id 4 sin segundo apellido; id 5 inactivo con ventas; id 7 sin ventas; id 8 sin muestreos; id 10 y 12 sin cuenta.

INSERT INTO employee_address (id_employee, street, zip, int_number, ext_number) VALUES
  (1,'Calle Ejemplo 10','34000',NULL,'10'),
  (2,'Av. Muestra 22','34010',NULL,'22'),
  (3,'Calle Prueba 5','34020','B','5'),
  (6,'Privada Demo 8','34030',NULL,'8'),
  (9,'Calle Ejemplo 99','34000','2','99');

INSERT INTO employee_contact (id_employee, cellphone, telephone, email) VALUES
  (1,'6180000001','6181000001','responsable1@example.com'),
  (2,'6180000002',NULL,'empleado2@example.com'),
  (3,'6180000003','6181000003','empleado3@example.com'),
  (4,'6180000004',NULL,NULL),
  (6,'6180000006',NULL,'empleado6@example.com'),
  (9,'6180000009',NULL,'empleado9@example.com'),
  (11,'6180000011','6181000011','responsable11@example.com');

-- Cuentas de acceso: el hash se calcula en la BD con bcrypt (costo 10). El texto plano no se guarda.
INSERT INTO logeo (id_employee, id_status, username, password)
SELECT v.id_employee, v.id_status, v.username, crypt('Prueba#2026', gen_salt('bf', 10))
FROM (VALUES
  (1,1,'responsable1'),
  (2,1,'empleado2'),
  (3,1,'empleado3'),
  (4,1,'empleado4'),
  (5,2,'empleado5'),
  (6,1,'empleado6'),
  (7,1,'empleado7'),
  (8,1,'empleado8'),
  (9,1,'empleado9'),
  (11,1,'responsable11')
) AS v(id_employee, id_status, username);

-- Bitácora: una fila de alta por cuenta + dos cambios posteriores
INSERT INTO log (id_login, username, id_status, id_rol, date_modification)
SELECT l.id_login, l.username, l.id_status, e.id_rol,
       TIMESTAMP '2026-10-01 08:00:00' + make_interval(mins => l.id_login)
FROM logeo l JOIN employee e ON e.id_employee = l.id_employee;

INSERT INTO log (id_login, username, id_status, id_rol, date_modification)
SELECT l.id_login, l.username, 2, e.id_rol, TIMESTAMP '2026-10-20 09:00:00'    -- baja de empleado5
FROM logeo l JOIN employee e ON e.id_employee = l.id_employee WHERE l.username = 'empleado5';

INSERT INTO sells (id_employee, sold_at, type, amount) VALUES
  (2,TIMESTAMP '2026-10-01 09:15:00','ventana',45.00),
  (3,TIMESTAMP '2026-10-01 10:40:00','ruta',120.00),
  (2,TIMESTAMP '2026-10-02 11:05:00','ventana',30.00),
  (4,TIMESTAMP '2026-10-03 16:20:00','ruta',240.00),
  (3,TIMESTAMP '2026-10-05 08:50:00','ventana',70.00),
  (2,TIMESTAMP '2026-10-07 13:30:00','ventana',55.00),
  (4,TIMESTAMP '2026-10-08 17:10:00','ruta',180.00),
  (1,TIMESTAMP '2026-10-10 12:00:00','ventana',25.00),
  (3,TIMESTAMP '2026-10-12 09:45:00','ruta',150.00),
  (2,TIMESTAMP '2026-10-14 15:25:00','ventana',60.00),
  (4,TIMESTAMP '2026-10-15 23:59:59','ruta',90.00),  -- LÍMITE: último segundo de la 1a quincena
  (3,TIMESTAMP '2026-10-16 00:00:00','ventana',35.00),  -- LÍMITE: primer segundo de la 2a quincena
  (2,TIMESTAMP '2026-10-17 10:10:00','ventana',40.00),
  (4,TIMESTAMP '2026-10-19 18:05:00','ruta',210.00),
  (3,TIMESTAMP '2026-10-20 09:00:00','ventana',65.00),
  (6,TIMESTAMP '2026-10-22 14:15:00','ruta',130.00),
  (2,TIMESTAMP '2026-10-24 11:50:00','ventana',50.00),
  (6,TIMESTAMP '2026-10-26 16:40:00','ruta',175.00),
  (3,TIMESTAMP '2026-10-28 08:30:00','ventana',80.00),
  (4,TIMESTAMP '2026-10-29 17:55:00','ruta',160.00),
  (2,TIMESTAMP '2026-10-31 12:20:00','ventana',45.00),
  (5,TIMESTAMP '2026-09-28 10:00:00','ventana',20.00),  -- LÍMITE: venta de empleado inactivo, fuera de octubre
  (2,TIMESTAMP '2026-11-02 09:30:00','ventana',55.00),
  (3,TIMESTAMP '2026-11-03 10:45:00','ruta',140.00),
  (1,TIMESTAMP '2026-11-04 13:15:00','ventana',38.50),
  (6,TIMESTAMP '2026-11-05 08:20:00','ruta',125.00);

-- Entregas (solo ventas de ruta; el id_sell sigue el orden de los INSERT anteriores)
INSERT INTO sell_delivery (id_sell, address, reference) VALUES
  (2,'Calle Ejemplo 101, Col. Centro','Portón verde'),
  (4,'Av. Muestra 250, Col. Jardines',NULL),
  (7,'Calle Prueba 33, Fracc. Las Flores','Frente a la tienda'),
  (9,'Calle Ejemplo 415, Col. Norte',NULL),
  (11,'Privada Demo 12, Col. Sur','Casa azul'),
  (14,'Av. Muestra 780, Col. Centro',NULL),
  (16,'Calle Prueba 90, Col. Industrial','Junto a la bodega'),
  (18,'Calle Ejemplo 58, Fracc. Las Flores',NULL),
  (20,'Av. Muestra 301, Col. Jardines','Reja negra'),
  (24,'Calle Demo 77, Col. Norte',NULL),
  (26,'Privada Demo 5, Col. Sur','Segundo piso');

INSERT INTO expenditures (id_employee, spent_at, amount, reason) VALUES
  (1,TIMESTAMP '2026-10-02 10:00:00',85.00,'Compra de sales y cartuchos de filtro'),
  (1,TIMESTAMP '2026-10-05 11:30:00',42.50,'Pago de recibo de luz'),
  (2,TIMESTAMP '2026-10-08 09:20:00',50.00,'Gasolina para reparto'),
  (1,TIMESTAMP '2026-10-12 12:00:00',120.00,'Mantenimiento de bomba'),
  (3,TIMESTAMP '2026-10-15 14:10:00',35.00,'Garrafones nuevos'),
  (1,TIMESTAMP '2026-10-16 10:45:00',30.00,'Cloro y reactivos de prueba'),
  (2,TIMESTAMP '2026-10-19 16:00:00',60.00,'Gasolina para reparto'),
  (1,TIMESTAMP '2026-10-22 09:30:00',60.00,'Pago de agua de la red'),
  (4,TIMESTAMP '2026-10-25 13:00:00',25.00,'Refacciones de carretilla'),
  (1,TIMESTAMP '2026-10-28 11:15:00',98.00,'Reparación de tanque'),
  (2,TIMESTAMP '2026-10-30 15:40:00',55.00,'Gasolina para reparto'),
  (1,TIMESTAMP '2026-11-03 10:10:00',25.00,'Papelería y bolsas');

-- Cortes quincenales de octubre: se calculan desde las ventas para que coincidan (RN-08)
INSERT INTO closings_cash (id_employee, date, date_start, date_finish, amount_window, amount_route, amount)
SELECT 1, p.fin + 1, p.ini, p.fin,
       COALESCE(SUM(s.amount) FILTER (WHERE s.type = 'ventana'), 0),
       COALESCE(SUM(s.amount) FILTER (WHERE s.type = 'ruta'), 0),
       COALESCE(SUM(s.amount), 0)
FROM (VALUES (DATE '2026-10-01', DATE '2026-10-15'),
             (DATE '2026-10-16', DATE '2026-10-31')) AS p(ini, fin)
LEFT JOIN sells s ON s.sold_at >= p.ini AND s.sold_at < p.fin + 1
GROUP BY p.ini, p.fin;

INSERT INTO sampling_point (name) VALUES
  ('Entrada (agua de red)'),
  ('Salida de filtros'),
  ('Salida de osmosis'),
  ('Garrafón lleno');   -- LÍMITE: 'Salida de filtros' (id 2) queda sin mediciones

INSERT INTO sampling_log (id_employee, sampled_at) VALUES
  (2,TIMESTAMP '2026-10-01 08:00:00'),
  (3,TIMESTAMP '2026-10-03 08:10:00'),
  (2,TIMESTAMP '2026-10-06 08:05:00'),
  (4,TIMESTAMP '2026-10-09 08:20:00'),
  (3,TIMESTAMP '2026-10-13 08:00:00'),
  (2,TIMESTAMP '2026-10-16 08:15:00'),
  (4,TIMESTAMP '2026-10-20 08:05:00'),
  (6,TIMESTAMP '2026-10-23 08:30:00'),
  (2,TIMESTAMP '2026-10-27 08:00:00'),
  (3,TIMESTAMP '2026-10-30 08:10:00'),
  (1,TIMESTAMP '2026-11-02 08:00:00'),
  (4,TIMESTAMP '2026-11-04 08:05:00');

INSERT INTO parameter_measurement (id_sampling_log, id_sampling_point, chlorine, ph, hardness, sst, temperature) VALUES
  (1,1,0.80,7.40,180.00,310.00,22.00),
  (1,3,0.02,7.00,12.00,25.00,22.50),
  (2,1,0.75,7.35,185.00,300.00,23.00),
  (2,4,0.01,6.90,10.00,22.00,23.00),
  (3,1,0.90,7.50,190.00,320.00,22.00),
  (3,3,0.03,7.10,15.00,28.00,22.00),
  (4,3,0.02,7.00,11.00,24.00,22.50),
  (4,4,0.01,6.95,10.00,23.00,22.50),
  (5,1,1.80,7.60,200.00,350.00,24.00),  -- LÍMITE: cloro alto en la entrada
  (5,3,0.05,7.20,14.00,27.00,24.00),
  (6,3,0.02,9.10,12.00,26.00,23.00),  -- LÍMITE: pH fuera de rango
  (6,4,0.02,7.00,12.00,25.00,23.00),
  (7,1,0.85,7.45,195.00,520.00,25.00),  -- LÍMITE: sólidos altos
  (7,3,0.02,7.05,13.00,26.00,25.00),
  (8,3,0.01,7.00,10.00,22.00,22.00),
  (8,4,0.01,7.00,11.00,23.00,22.00),
  (9,1,0.80,7.40,320.00,330.00,21.00),  -- LÍMITE: dureza alta
  (9,4,0.02,7.00,12.00,25.00,21.00),
  (10,3,0.02,7.10,12.00,24.00,21.50),
  (10,4,0.01,7.00,11.00,23.00,21.50),
  (11,1,0.78,7.38,182.00,305.00,20.00),
  (11,3,0.02,7.00,10.00,22.00,20.00),
  (12,3,0.02,7.05,11.00,23.00,20.50),
  (12,4,0.01,6.98,10.00,22.00,20.50);

-- Verificación rápida (debe dar 12, 26, 11, 12, 12, 24)
SELECT (SELECT count(*) FROM employee)              AS empleados,
       (SELECT count(*) FROM sells)                 AS ventas,
       (SELECT count(*) FROM sell_delivery)         AS entregas,
       (SELECT count(*) FROM expenditures)          AS egresos,
       (SELECT count(*) FROM sampling_log)          AS capturas_calidad,
       (SELECT count(*) FROM parameter_measurement) AS mediciones;
