--
-- PostgreSQL database dump
--

\restrict lmL7UmL1aQjk85uAQHZMwdVSLLD9fkUmQjGy0cgIjMOBj4RKDI6ZSHTwpRPbcqA

-- Dumped from database version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)

-- Started on 2026-11-19 01:18:46 CST

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- TOC entry 6 (class 2615 OID 16389)
-- Name: agua_inmaculada; Type: SCHEMA; Schema: -; Owner: postgres
--

CREATE SCHEMA agua_inmaculada;


ALTER SCHEMA agua_inmaculada OWNER TO postgres;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 216 (class 1259 OID 16390)
-- Name: closings_cash; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.closings_cash (
    id_closing_cash integer NOT NULL,
    id_employee integer NOT NULL,
    date date NOT NULL,
    date_start date NOT NULL,
    date_finish date NOT NULL,
    amount numeric NOT NULL
);


ALTER TABLE agua_inmaculada.closings_cash OWNER TO postgres;

--
-- TOC entry 3558 (class 0 OID 0)
-- Dependencies: 216
-- Name: TABLE closings_cash; Type: COMMENT; Schema: agua_inmaculada; Owner: postgres
--

COMMENT ON TABLE agua_inmaculada.closings_cash IS 'regiatros de corte de caja';


--
-- TOC entry 217 (class 1259 OID 16395)
-- Name: employee; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.employee (
    id_employee integer NOT NULL,
    id_status integer NOT NULL,
    name character varying NOT NULL,
    name2 character varying,
    lastname character varying NOT NULL,
    lastname2 character varying,
    birthdate date NOT NULL
);


ALTER TABLE agua_inmaculada.employee OWNER TO postgres;

--
-- TOC entry 218 (class 1259 OID 16400)
-- Name: employee-sampling_log; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada."employee-sampling_log" (
    id_sampling_log integer,
    id_employee integer NOT NULL
);


ALTER TABLE agua_inmaculada."employee-sampling_log" OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 16403)
-- Name: employee_address; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.employee_address (
    id_employee integer NOT NULL,
    street character varying NOT NULL,
    zip character varying NOT NULL,
    int_number character varying,
    ext_number character varying
);


ALTER TABLE agua_inmaculada.employee_address OWNER TO postgres;

--
-- TOC entry 220 (class 1259 OID 16408)
-- Name: employee_contact; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.employee_contact (
    id_employee integer,
    cellphone integer,
    telephone integer,
    email character varying
);


ALTER TABLE agua_inmaculada.employee_contact OWNER TO postgres;

--
-- TOC entry 221 (class 1259 OID 16413)
-- Name: employee_rol; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.employee_rol (
    id_employee integer NOT NULL,
    id_rol integer NOT NULL
);


ALTER TABLE agua_inmaculada.employee_rol OWNER TO postgres;

--
-- TOC entry 222 (class 1259 OID 16416)
-- Name: expenditures; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.expenditures (
    id_expenditures integer NOT NULL,
    id_employee integer NOT NULL,
    date date NOT NULL,
    amount numeric NOT NULL,
    reason text NOT NULL
);


ALTER TABLE agua_inmaculada.expenditures OWNER TO postgres;

--
-- TOC entry 3559 (class 0 OID 0)
-- Dependencies: 222
-- Name: TABLE expenditures; Type: COMMENT; Schema: agua_inmaculada; Owner: postgres
--

COMMENT ON TABLE agua_inmaculada.expenditures IS 'registro de egresos';


--
-- TOC entry 223 (class 1259 OID 16421)
-- Name: log; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.log (
    id_login integer NOT NULL,
    username character varying NOT NULL,
    id_status integer NOT NULL,
    id_rol integer NOT NULL,
    date_modification date NOT NULL,
    id_log integer NOT NULL
);


ALTER TABLE agua_inmaculada.log OWNER TO postgres;

--
-- TOC entry 224 (class 1259 OID 16426)
-- Name: log_id_log_seq; Type: SEQUENCE; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE agua_inmaculada.log ALTER COLUMN id_log ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME agua_inmaculada.log_id_log_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 225 (class 1259 OID 16427)
-- Name: logeo; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.logeo (
    id_login integer NOT NULL,
    id_status integer NOT NULL,
    id_employee integer,
    username character varying NOT NULL,
    password character varying NOT NULL
);


ALTER TABLE agua_inmaculada.logeo OWNER TO postgres;

--
-- TOC entry 226 (class 1259 OID 16432)
-- Name: parameter_measurement; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.parameter_measurement (
    id_measurement integer NOT NULL,
    id_sampling_log integer NOT NULL,
    chlorine real,
    ph real,
    hardness character varying(10),
    sst real,
    temperature real
);


ALTER TABLE agua_inmaculada.parameter_measurement OWNER TO postgres;

--
-- TOC entry 235 (class 1259 OID 16563)
-- Name: parameter_measurement_id_measurement_seq; Type: SEQUENCE; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE agua_inmaculada.parameter_measurement ALTER COLUMN id_measurement ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME agua_inmaculada.parameter_measurement_id_measurement_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 227 (class 1259 OID 16435)
-- Name: rol; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.rol (
    id_rol integer NOT NULL,
    rol character varying NOT NULL,
    clave character varying
);


ALTER TABLE agua_inmaculada.rol OWNER TO postgres;

--
-- TOC entry 228 (class 1259 OID 16438)
-- Name: sampling_log; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.sampling_log (
    id_sampling_log integer NOT NULL,
    id_employee integer NOT NULL,
    date_time timestamp without time zone,
    id_sampling_point integer
);


ALTER TABLE agua_inmaculada.sampling_log OWNER TO postgres;

--
-- TOC entry 234 (class 1259 OID 16562)
-- Name: sampling_log_id_sampling_log_seq; Type: SEQUENCE; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE agua_inmaculada.sampling_log ALTER COLUMN id_sampling_log ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME agua_inmaculada.sampling_log_id_sampling_log_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 229 (class 1259 OID 16441)
-- Name: sampling_point; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.sampling_point (
    id_sampling_point integer NOT NULL,
    name character varying NOT NULL,
    clave character varying(5) NOT NULL
);


ALTER TABLE agua_inmaculada.sampling_point OWNER TO postgres;

--
-- TOC entry 233 (class 1259 OID 16561)
-- Name: sampling_point_id_sampling_point_seq; Type: SEQUENCE; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE agua_inmaculada.sampling_point ALTER COLUMN id_sampling_point ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME agua_inmaculada.sampling_point_id_sampling_point_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 230 (class 1259 OID 16446)
-- Name: sells; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.sells (
    id_sell integer NOT NULL,
    id_employee integer NOT NULL,
    date date NOT NULL,
    type character varying NOT NULL,
    amount numeric NOT NULL
);


ALTER TABLE agua_inmaculada.sells OWNER TO postgres;

--
-- TOC entry 3560 (class 0 OID 0)
-- Dependencies: 230
-- Name: TABLE sells; Type: COMMENT; Schema: agua_inmaculada; Owner: postgres
--

COMMENT ON TABLE agua_inmaculada.sells IS 'registro de ingresos/ventas';


--
-- TOC entry 232 (class 1259 OID 16560)
-- Name: sells_id_sell_seq; Type: SEQUENCE; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE agua_inmaculada.sells ALTER COLUMN id_sell ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME agua_inmaculada.sells_id_sell_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 231 (class 1259 OID 16451)
-- Name: status; Type: TABLE; Schema: agua_inmaculada; Owner: postgres
--

CREATE TABLE agua_inmaculada.status (
    id_status integer NOT NULL,
    active boolean NOT NULL,
    inactive boolean NOT NULL
);


ALTER TABLE agua_inmaculada.status OWNER TO postgres;

--
-- TOC entry 3533 (class 0 OID 16390)
-- Dependencies: 216
-- Data for Name: closings_cash; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.closings_cash (id_closing_cash, id_employee, date, date_start, date_finish, amount) FROM stdin;
\.


--
-- TOC entry 3534 (class 0 OID 16395)
-- Dependencies: 217
-- Data for Name: employee; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.employee (id_employee, id_status, name, name2, lastname, lastname2, birthdate) FROM stdin;
0	0	Sebastián	Gilberto	Rios	Rivera	2007-11-27
\.


--
-- TOC entry 3535 (class 0 OID 16400)
-- Dependencies: 218
-- Data for Name: employee-sampling_log; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada."employee-sampling_log" (id_sampling_log, id_employee) FROM stdin;
\.


--
-- TOC entry 3536 (class 0 OID 16403)
-- Dependencies: 219
-- Data for Name: employee_address; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.employee_address (id_employee, street, zip, int_number, ext_number) FROM stdin;
\.


--
-- TOC entry 3537 (class 0 OID 16408)
-- Dependencies: 220
-- Data for Name: employee_contact; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.employee_contact (id_employee, cellphone, telephone, email) FROM stdin;
\.


--
-- TOC entry 3538 (class 0 OID 16413)
-- Dependencies: 221
-- Data for Name: employee_rol; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.employee_rol (id_employee, id_rol) FROM stdin;
0	1
\.


--
-- TOC entry 3539 (class 0 OID 16416)
-- Dependencies: 222
-- Data for Name: expenditures; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.expenditures (id_expenditures, id_employee, date, amount, reason) FROM stdin;
\.


--
-- TOC entry 3540 (class 0 OID 16421)
-- Dependencies: 223
-- Data for Name: log; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.log (id_login, username, id_status, id_rol, date_modification, id_log) FROM stdin;
0	sebastian	0	1	2026-10-16	1
0	admin	0	1	2026-10-27	3
0	admin	0	1	2026-10-27	5
0	admin	0	1	2026-10-27	6
0	admin	0	1	2026-11-18	7
0	admin	0	1	2026-11-18	8
0	admin	0	1	2026-11-18	9
0	admin	0	1	2026-11-18	10
0	admin	0	1	2026-11-19	11
0	admin	0	1	2026-11-19	12
\.


--
-- TOC entry 3542 (class 0 OID 16427)
-- Dependencies: 225
-- Data for Name: logeo; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.logeo (id_login, id_status, id_employee, username, password) FROM stdin;
0	0	0	admin	admin123
\.


--
-- TOC entry 3543 (class 0 OID 16432)
-- Dependencies: 226
-- Data for Name: parameter_measurement; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.parameter_measurement (id_measurement, id_sampling_log, chlorine, ph, hardness, sst, temperature) FROM stdin;
1	1	2	\N	\N	\N	\N
2	2	2	5	<25	\N	\N
3	3	\N	2	\N	\N	\N
4	4	\N	6	8	\N	\N
5	5	0	6.8	<25	17	25
\.


--
-- TOC entry 3544 (class 0 OID 16435)
-- Dependencies: 227
-- Data for Name: rol; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.rol (id_rol, rol, clave) FROM stdin;
1	Administrador	ADMN
2	Empleado	EMPL
\.


--
-- TOC entry 3545 (class 0 OID 16438)
-- Dependencies: 228
-- Data for Name: sampling_log; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.sampling_log (id_sampling_log, id_employee, date_time, id_sampling_point) FROM stdin;
1	0	2026-11-18 12:49:00	1
2	0	2026-11-18 12:49:00	3
3	0	2026-11-18 13:41:00	3
4	0	2026-11-18 13:41:00	3
5	0	2026-11-18 13:41:00	4
\.


--
-- TOC entry 3546 (class 0 OID 16441)
-- Dependencies: 229
-- Data for Name: sampling_point; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.sampling_point (id_sampling_point, name, clave) FROM stdin;
1	Agua cruda	CRU
2	Filtro carbón activado	FCA
3	Intercambiador	INT
4	Agua purificada	PUR
\.


--
-- TOC entry 3547 (class 0 OID 16446)
-- Dependencies: 230
-- Data for Name: sells; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.sells (id_sell, id_employee, date, type, amount) FROM stdin;
1	0	2026-11-18	Ventana	180
\.


--
-- TOC entry 3548 (class 0 OID 16451)
-- Dependencies: 231
-- Data for Name: status; Type: TABLE DATA; Schema: agua_inmaculada; Owner: postgres
--

COPY agua_inmaculada.status (id_status, active, inactive) FROM stdin;
0	t	f
\.


--
-- TOC entry 3561 (class 0 OID 0)
-- Dependencies: 224
-- Name: log_id_log_seq; Type: SEQUENCE SET; Schema: agua_inmaculada; Owner: postgres
--

SELECT pg_catalog.setval('agua_inmaculada.log_id_log_seq', 12, true);


--
-- TOC entry 3562 (class 0 OID 0)
-- Dependencies: 235
-- Name: parameter_measurement_id_measurement_seq; Type: SEQUENCE SET; Schema: agua_inmaculada; Owner: postgres
--

SELECT pg_catalog.setval('agua_inmaculada.parameter_measurement_id_measurement_seq', 5, true);


--
-- TOC entry 3563 (class 0 OID 0)
-- Dependencies: 234
-- Name: sampling_log_id_sampling_log_seq; Type: SEQUENCE SET; Schema: agua_inmaculada; Owner: postgres
--

SELECT pg_catalog.setval('agua_inmaculada.sampling_log_id_sampling_log_seq', 5, true);


--
-- TOC entry 3564 (class 0 OID 0)
-- Dependencies: 233
-- Name: sampling_point_id_sampling_point_seq; Type: SEQUENCE SET; Schema: agua_inmaculada; Owner: postgres
--

SELECT pg_catalog.setval('agua_inmaculada.sampling_point_id_sampling_point_seq', 4, true);


--
-- TOC entry 3565 (class 0 OID 0)
-- Dependencies: 232
-- Name: sells_id_sell_seq; Type: SEQUENCE SET; Schema: agua_inmaculada; Owner: postgres
--

SELECT pg_catalog.setval('agua_inmaculada.sells_id_sell_seq', 1, true);


--
-- TOC entry 3347 (class 2606 OID 16455)
-- Name: closings_cash closings_cash_pk; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.closings_cash
    ADD CONSTRAINT closings_cash_pk PRIMARY KEY (id_closing_cash);


--
-- TOC entry 3353 (class 2606 OID 16457)
-- Name: employee_contact employee_contact_unique; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.employee_contact
    ADD CONSTRAINT employee_contact_unique UNIQUE (email);


--
-- TOC entry 3349 (class 2606 OID 16459)
-- Name: employee employee_pk; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.employee
    ADD CONSTRAINT employee_pk PRIMARY KEY (id_employee);


--
-- TOC entry 3351 (class 2606 OID 16461)
-- Name: employee-sampling_log employee_sampling_log_pk; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada."employee-sampling_log"
    ADD CONSTRAINT employee_sampling_log_pk PRIMARY KEY (id_employee);


--
-- TOC entry 3355 (class 2606 OID 16463)
-- Name: expenditures expenditures_pk; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.expenditures
    ADD CONSTRAINT expenditures_pk PRIMARY KEY (id_expenditures);


--
-- TOC entry 3357 (class 2606 OID 16465)
-- Name: log log_pkey; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.log
    ADD CONSTRAINT log_pkey PRIMARY KEY (id_log);


--
-- TOC entry 3359 (class 2606 OID 16467)
-- Name: logeo logeo_unique; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.logeo
    ADD CONSTRAINT logeo_unique UNIQUE (username);


--
-- TOC entry 3361 (class 2606 OID 16469)
-- Name: parameter_measurement parameter_measurement_pk; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.parameter_measurement
    ADD CONSTRAINT parameter_measurement_pk PRIMARY KEY (id_measurement);


--
-- TOC entry 3363 (class 2606 OID 16471)
-- Name: rol rol_pk; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.rol
    ADD CONSTRAINT rol_pk PRIMARY KEY (id_rol);


--
-- TOC entry 3365 (class 2606 OID 16473)
-- Name: sampling_log sampling_log_pk; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.sampling_log
    ADD CONSTRAINT sampling_log_pk PRIMARY KEY (id_sampling_log);


--
-- TOC entry 3367 (class 2606 OID 16565)
-- Name: sampling_point sampling_point_clave_key; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.sampling_point
    ADD CONSTRAINT sampling_point_clave_key UNIQUE (clave);


--
-- TOC entry 3369 (class 2606 OID 16475)
-- Name: sampling_point sampling_point_pk; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.sampling_point
    ADD CONSTRAINT sampling_point_pk PRIMARY KEY (id_sampling_point);


--
-- TOC entry 3371 (class 2606 OID 16477)
-- Name: sells sells_pk; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.sells
    ADD CONSTRAINT sells_pk PRIMARY KEY (id_sell);


--
-- TOC entry 3373 (class 2606 OID 16479)
-- Name: status status_pk; Type: CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.status
    ADD CONSTRAINT status_pk PRIMARY KEY (id_status);


--
-- TOC entry 3374 (class 2606 OID 16480)
-- Name: closings_cash closings_cash_employee_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.closings_cash
    ADD CONSTRAINT closings_cash_employee_fk FOREIGN KEY (id_employee) REFERENCES agua_inmaculada.employee(id_employee);


--
-- TOC entry 3377 (class 2606 OID 16485)
-- Name: employee_address employee_address_employee_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.employee_address
    ADD CONSTRAINT employee_address_employee_fk FOREIGN KEY (id_employee) REFERENCES agua_inmaculada.employee(id_employee);


--
-- TOC entry 3378 (class 2606 OID 16490)
-- Name: employee_contact employee_contact_employee_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.employee_contact
    ADD CONSTRAINT employee_contact_employee_fk FOREIGN KEY (id_employee) REFERENCES agua_inmaculada.employee(id_employee);


--
-- TOC entry 3379 (class 2606 OID 16495)
-- Name: employee_rol employee_rol_employee_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.employee_rol
    ADD CONSTRAINT employee_rol_employee_fk FOREIGN KEY (id_employee) REFERENCES agua_inmaculada.employee(id_employee);


--
-- TOC entry 3380 (class 2606 OID 16500)
-- Name: employee_rol employee_rol_rol_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.employee_rol
    ADD CONSTRAINT employee_rol_rol_fk FOREIGN KEY (id_rol) REFERENCES agua_inmaculada.rol(id_rol);


--
-- TOC entry 3376 (class 2606 OID 16505)
-- Name: employee-sampling_log employee_sampling_log_sampling_log_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada."employee-sampling_log"
    ADD CONSTRAINT employee_sampling_log_sampling_log_fk FOREIGN KEY (id_sampling_log) REFERENCES agua_inmaculada.sampling_log(id_sampling_log);


--
-- TOC entry 3375 (class 2606 OID 16510)
-- Name: employee employee_status_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.employee
    ADD CONSTRAINT employee_status_fk FOREIGN KEY (id_status) REFERENCES agua_inmaculada.status(id_status);


--
-- TOC entry 3381 (class 2606 OID 16515)
-- Name: expenditures expenditures_employee_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.expenditures
    ADD CONSTRAINT expenditures_employee_fk FOREIGN KEY (id_employee) REFERENCES agua_inmaculada.employee(id_employee);


--
-- TOC entry 3382 (class 2606 OID 16520)
-- Name: log log_rol_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.log
    ADD CONSTRAINT log_rol_fk FOREIGN KEY (id_rol) REFERENCES agua_inmaculada.rol(id_rol);


--
-- TOC entry 3383 (class 2606 OID 16525)
-- Name: log log_status_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.log
    ADD CONSTRAINT log_status_fk FOREIGN KEY (id_status) REFERENCES agua_inmaculada.status(id_status);


--
-- TOC entry 3384 (class 2606 OID 16530)
-- Name: logeo logeo_employee_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.logeo
    ADD CONSTRAINT logeo_employee_fk FOREIGN KEY (id_employee) REFERENCES agua_inmaculada.employee(id_employee);


--
-- TOC entry 3385 (class 2606 OID 16535)
-- Name: logeo logeo_status_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.logeo
    ADD CONSTRAINT logeo_status_fk FOREIGN KEY (id_status) REFERENCES agua_inmaculada.status(id_status);


--
-- TOC entry 3386 (class 2606 OID 16540)
-- Name: parameter_measurement parameter_measurement_sampling_log_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.parameter_measurement
    ADD CONSTRAINT parameter_measurement_sampling_log_fk FOREIGN KEY (id_sampling_log) REFERENCES agua_inmaculada.sampling_log(id_sampling_log);


--
-- TOC entry 3387 (class 2606 OID 16545)
-- Name: sampling_log sampling_log_employee_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.sampling_log
    ADD CONSTRAINT sampling_log_employee_fk FOREIGN KEY (id_employee) REFERENCES agua_inmaculada.employee(id_employee);


--
-- TOC entry 3388 (class 2606 OID 16570)
-- Name: sampling_log sampling_log_sampling_point_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.sampling_log
    ADD CONSTRAINT sampling_log_sampling_point_fk FOREIGN KEY (id_sampling_point) REFERENCES agua_inmaculada.sampling_point(id_sampling_point);


--
-- TOC entry 3389 (class 2606 OID 16555)
-- Name: sells sells_employee_fk; Type: FK CONSTRAINT; Schema: agua_inmaculada; Owner: postgres
--

ALTER TABLE ONLY agua_inmaculada.sells
    ADD CONSTRAINT sells_employee_fk FOREIGN KEY (id_employee) REFERENCES agua_inmaculada.employee(id_employee);


-- Completed on 2026-11-19 01:18:47 CST

--
-- PostgreSQL database dump complete
--

\unrestrict lmL7UmL1aQjk85uAQHZMwdVSLLD9fkUmQjGy0cgIjMOBj4RKDI6ZSHTwpRPbcqA

