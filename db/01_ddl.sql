-- =====================================================================
-- 01_ddl.sql · Proyecto VEPO · Agua Inmaculada (sucursal Porfirio Díaz)
-- SGBD: PostgreSQL 18  |  Esquema: agua_inmaculada
-- Ejecutar primero. Es re-ejecutable: borra y vuelve a crear el esquema.
-- =====================================================================
-- pgcrypto (crypt / gen_salt con bcrypt) se instala en public, fuera del esquema del proyecto
CREATE EXTENSION IF NOT EXISTS pgcrypto WITH SCHEMA public;

DROP SCHEMA IF EXISTS agua_inmaculada CASCADE;
CREATE SCHEMA agua_inmaculada;
SET search_path = agua_inmaculada, public;

-- ---------- Catálogos ------------------------------------------------
CREATE TABLE status (
    id_status smallint    PRIMARY KEY,
    name      varchar(20) NOT NULL UNIQUE
);
COMMENT ON TABLE status IS 'Catálogo de estados (activo / inactivo). Reemplaza los dos booleanos active/inactive.';

CREATE TABLE rol (
    id_rol smallint    PRIMARY KEY,
    name   varchar(20) NOT NULL UNIQUE
);
COMMENT ON TABLE rol IS 'Catálogo de roles (RF-03): empleado y responsable.';

-- ---------- Empleados ------------------------------------------------
CREATE TABLE employee (
    id_employee integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_status   smallint     NOT NULL DEFAULT 1
                REFERENCES status(id_status) ON UPDATE CASCADE ON DELETE RESTRICT,
    id_rol      smallint     NOT NULL DEFAULT 1
                REFERENCES rol(id_rol)       ON UPDATE CASCADE ON DELETE RESTRICT,
    name        varchar(40)  NOT NULL CHECK (btrim(name) <> ''),
    name2       varchar(40),
    lastname    varchar(40)  NOT NULL CHECK (btrim(lastname) <> ''),
    lastname2   varchar(40),
    birthdate   date         NOT NULL CHECK (birthdate <= CURRENT_DATE - INTERVAL '16 years')
);
COMMENT ON TABLE employee IS 'Personas que trabajan en la sucursal. El rol es uno solo por persona (el responsable hereda al empleado).';

CREATE TABLE employee_address (
    id_employee integer     PRIMARY KEY
                REFERENCES employee(id_employee) ON UPDATE CASCADE ON DELETE CASCADE,
    street      varchar(80) NOT NULL,
    zip         char(5)     NOT NULL CHECK (zip ~ '^[0-9]{5}$'),
    int_number  varchar(10),
    ext_number  varchar(10)
);

CREATE TABLE employee_contact (
    id_employee integer     PRIMARY KEY
                REFERENCES employee(id_employee) ON UPDATE CASCADE ON DELETE CASCADE,
    cellphone   varchar(10) CHECK (cellphone  ~ '^[0-9]{10}$'),
    telephone   varchar(10) CHECK (telephone  ~ '^[0-9]{10}$'),
    email       varchar(100) UNIQUE CHECK (email ~ '^[^@\s]+@[^@\s]+\.[^@\s]+$')
);

-- ---------- Acceso (CU-01, CU-04) -----------------------------------
CREATE TABLE logeo (
    id_login    integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_employee integer      NOT NULL UNIQUE          -- una cuenta por empleado
                REFERENCES employee(id_employee) ON UPDATE CASCADE ON DELETE RESTRICT,
    id_status   smallint     NOT NULL DEFAULT 1
                REFERENCES status(id_status)     ON UPDATE CASCADE ON DELETE RESTRICT,
    username    varchar(30)  NOT NULL UNIQUE          -- RN-12
                CHECK (username ~ '^[a-z0-9._-]{4,30}$'),
    password    varchar(100) NOT NULL                 -- RN-02: SOLO hash bcrypt
                CHECK (password ~ '^\$2[abxy]\$[0-9]{2}\$.{53}$')
);
COMMENT ON COLUMN logeo.password IS 'Hash bcrypt ($2b$...). Nunca texto plano (RN-02).';

CREATE TABLE log (
    id_log            integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_login          integer     NOT NULL
                      REFERENCES logeo(id_login) ON UPDATE CASCADE ON DELETE RESTRICT,
    username          varchar(30) NOT NULL,           -- copia histórica (si luego cambia el usuario)
    id_status         smallint    NOT NULL
                      REFERENCES status(id_status) ON UPDATE CASCADE ON DELETE RESTRICT,
    id_rol            smallint    NOT NULL
                      REFERENCES rol(id_rol)       ON UPDATE CASCADE ON DELETE RESTRICT,
    date_modification timestamp   NOT NULL DEFAULT now()
);
COMMENT ON TABLE log IS 'Bitácora de cambios en cuentas (alta, cambio de rol o de estado).';

-- ---------- Ventas, egresos y cortes (CU-02, CU-03, CU-06) ----------
CREATE TABLE sells (
    id_sell     integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_employee integer       NOT NULL
                REFERENCES employee(id_employee) ON UPDATE CASCADE ON DELETE RESTRICT,
    sold_at     timestamp     NOT NULL DEFAULT now(),                         -- RN-04 fecha y hora
    type        varchar(10)   NOT NULL CHECK (type IN ('ventana','ruta')),    -- RN-05
    amount      numeric(10,2) NOT NULL CHECK (amount > 0)                     -- RN-03
);
COMMENT ON TABLE sells IS 'Ventas. Las ventas no se borran: si hay error, el Responsable las corrige.';

CREATE TABLE sell_delivery (               -- RN-06: datos mínimos de entrega (solo ruta)
    id_sell     integer PRIMARY KEY
                REFERENCES sells(id_sell) ON UPDATE CASCADE ON DELETE CASCADE,
    address     varchar(150) NOT NULL CHECK (btrim(address) <> ''),
    reference   varchar(100)
);
COMMENT ON TABLE sell_delivery IS 'Entrega a domicilio de una venta de ruta. Sin nombre ni teléfono del cliente (minimización de datos).';

CREATE TABLE expenditures (
    id_expenditures integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_employee     integer       NOT NULL
                    REFERENCES employee(id_employee) ON UPDATE CASCADE ON DELETE RESTRICT,
    spent_at        timestamp     NOT NULL DEFAULT now(),
    amount          numeric(10,2) NOT NULL CHECK (amount > 0),
    reason          text          NOT NULL CHECK (btrim(reason) <> '')
);
COMMENT ON TABLE expenditures IS 'Registro de egresos.';

CREATE TABLE closings_cash (
    id_closing_cash integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_employee     integer       NOT NULL
                    REFERENCES employee(id_employee) ON UPDATE CASCADE ON DELETE RESTRICT,
    date            date          NOT NULL DEFAULT CURRENT_DATE,   -- cuándo se generó
    date_start      date          NOT NULL,
    date_finish     date          NOT NULL,
    amount_window   numeric(12,2) NOT NULL CHECK (amount_window >= 0),
    amount_route    numeric(12,2) NOT NULL CHECK (amount_route  >= 0),
    amount          numeric(12,2) NOT NULL,
    CONSTRAINT ck_period CHECK (date_start <= date_finish),                      -- RN-09
    CONSTRAINT ck_total  CHECK (amount = amount_window + amount_route),          -- RN-08
    CONSTRAINT uq_period UNIQUE (date_start, date_finish)
);
COMMENT ON TABLE closings_cash IS 'Cortes guardados (historial, RF-06). Foto del total en ese momento.';

-- ---------- Calidad del agua (CU-05) --------------------------------
CREATE TABLE sampling_point (
    id_sampling_point smallint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name              varchar(60) NOT NULL UNIQUE
);
COMMENT ON TABLE sampling_point IS 'Catálogo de puntos de muestreo (ej. salida de osmosis, tanque).';

CREATE TABLE sampling_log (
    id_sampling_log integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_employee     integer   NOT NULL
                    REFERENCES employee(id_employee) ON UPDATE CASCADE ON DELETE RESTRICT,
    sampled_at      timestamp NOT NULL DEFAULT now()          -- RN-07 fecha y hora
);

CREATE TABLE parameter_measurement (
    id_measurement    integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_sampling_log   integer  NOT NULL
                      REFERENCES sampling_log(id_sampling_log)     ON UPDATE CASCADE ON DELETE CASCADE,
    id_sampling_point smallint NOT NULL
                      REFERENCES sampling_point(id_sampling_point) ON UPDATE CASCADE ON DELETE RESTRICT,
    chlorine          numeric(5,2) NOT NULL CHECK (chlorine    >= 0),
    ph                numeric(4,2) NOT NULL CHECK (ph BETWEEN 0 AND 14),
    hardness          numeric(6,2) NOT NULL CHECK (hardness    >= 0),
    sst               numeric(7,2) NOT NULL CHECK (sst         >= 0),
    temperature       numeric(5,2) NOT NULL CHECK (temperature BETWEEN 0 AND 100),
    CONSTRAINT uq_point_per_log UNIQUE (id_sampling_log, id_sampling_point)
);
COMMENT ON TABLE parameter_measurement IS 'Un registro por punto de muestreo dentro de una captura (sampling_log).';

-- ---------- Índices para las consultas frecuentes -------------------
CREATE INDEX ix_sells_sold_at    ON sells (sold_at);
CREATE INDEX ix_sells_employee   ON sells (id_employee);
CREATE INDEX ix_sampling_at      ON sampling_log (sampled_at);
CREATE INDEX ix_meas_log         ON parameter_measurement (id_sampling_log);
CREATE INDEX ix_exp_spent_at     ON expenditures (spent_at);
