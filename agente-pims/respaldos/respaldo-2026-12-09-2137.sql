--
-- PostgreSQL database dump
--

\restrict YCYLwo2kYQZk0wvNd4UA1DGz1uqISrXi9d9EzodoGsTqgJdq1NDDgREFjfveLCI

-- Dumped from database version 16.14
-- Dumped by pg_dump version 16.14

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

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: accion; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.accion (
    id integer NOT NULL,
    plan_id integer NOT NULL,
    descripcion text NOT NULL,
    responsable character varying(120) NOT NULL,
    plazo_dias integer NOT NULL,
    evidencia_cierre text,
    evidencia_presentada text,
    fecha_cierre date,
    estado character varying(12)
);


ALTER TABLE public.accion OWNER TO pims;

--
-- Name: accion_id_seq; Type: SEQUENCE; Schema: public; Owner: pims
--

CREATE SEQUENCE public.accion_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.accion_id_seq OWNER TO pims;

--
-- Name: accion_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: pims
--

ALTER SEQUENCE public.accion_id_seq OWNED BY public.accion.id;


--
-- Name: control; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.control (
    id character varying(4) NOT NULL,
    bloque character varying(1) NOT NULL,
    dominio character varying(1) NOT NULL,
    nombre text NOT NULL,
    ambito character varying(4) NOT NULL,
    evidencia_esperada character varying(300),
    iso character varying(120),
    ley character varying(160)
);


ALTER TABLE public.control OWNER TO pims;

--
-- Name: evaluacion; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.evaluacion (
    id integer NOT NULL,
    organizacion_id integer NOT NULL,
    origen character varying(12),
    informe_origen character varying(300),
    fecha_inicio date,
    estado character varying(20),
    fase_detalle character varying(300),
    creado timestamp with time zone,
    finalizado timestamp with time zone,
    indice_global double precision,
    indice_dominios json,
    confianza character varying(10),
    resumen text,
    limitaciones text,
    resumen_plan text,
    validacion json,
    error text,
    tokens_entrada integer,
    tokens_salida integer
);


ALTER TABLE public.evaluacion OWNER TO pims;

--
-- Name: evaluacion_id_seq; Type: SEQUENCE; Schema: public; Owner: pims
--

CREATE SEQUENCE public.evaluacion_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.evaluacion_id_seq OWNER TO pims;

--
-- Name: evaluacion_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: pims
--

ALTER SEQUENCE public.evaluacion_id_seq OWNED BY public.evaluacion.id;


--
-- Name: evidencia; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.evidencia (
    id integer NOT NULL,
    organizacion_id integer NOT NULL,
    titulo character varying(200) NOT NULL,
    tipo character varying(60),
    contenido text,
    creado timestamp with time zone
);


ALTER TABLE public.evidencia OWNER TO pims;

--
-- Name: evidencia_id_seq; Type: SEQUENCE; Schema: public; Owner: pims
--

CREATE SEQUENCE public.evidencia_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.evidencia_id_seq OWNER TO pims;

--
-- Name: evidencia_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: pims
--

ALTER SEQUENCE public.evidencia_id_seq OWNED BY public.evidencia.id;


--
-- Name: organizacion; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.organizacion (
    id integer NOT NULL,
    nombre character varying(200) NOT NULL,
    sector character varying(120) NOT NULL,
    tamano character varying(200),
    rol character varying(20) NOT NULL,
    alcance character varying(300),
    descripcion text,
    creado timestamp with time zone
);


ALTER TABLE public.organizacion OWNER TO pims;

--
-- Name: organizacion_id_seq; Type: SEQUENCE; Schema: public; Owner: pims
--

CREATE SEQUENCE public.organizacion_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.organizacion_id_seq OWNER TO pims;

--
-- Name: organizacion_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: pims
--

ALTER SEQUENCE public.organizacion_id_seq OWNED BY public.organizacion.id;


--
-- Name: plan_accion; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.plan_accion (
    id integer NOT NULL,
    evaluacion_id integer NOT NULL,
    codigo character varying(10) NOT NULL,
    tipo character varying(15),
    titulo character varying(300) NOT NULL,
    riesgo character varying(5),
    causa_categoria character varying(20),
    causa text,
    porques json,
    contencion text,
    contencion_dias integer,
    indicador text,
    meta character varying(200),
    metodo text,
    verificacion_dias integer,
    dependencias character varying(200),
    estado character varying(12),
    version integer,
    contencion_ejecutada date,
    fecha_cierre date,
    fecha_eficacia date,
    medicion text,
    dictamen text,
    historial json
);


ALTER TABLE public.plan_accion OWNER TO pims;

--
-- Name: plan_accion_id_seq; Type: SEQUENCE; Schema: public; Owner: pims
--

CREATE SEQUENCE public.plan_accion_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.plan_accion_id_seq OWNER TO pims;

--
-- Name: plan_accion_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: pims
--

ALTER SEQUENCE public.plan_accion_id_seq OWNED BY public.plan_accion.id;


--
-- Name: plan_brecha; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.plan_brecha (
    plan_id integer NOT NULL,
    resultado_id integer NOT NULL
);


ALTER TABLE public.plan_brecha OWNER TO pims;

--
-- Name: resultado_control; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.resultado_control (
    id integer NOT NULL,
    evaluacion_id integer NOT NULL,
    control_id character varying(4),
    codigo_origen character varying(12),
    controles_txt character varying(120),
    tratamiento_txt character varying(200),
    tratamiento_id integer,
    estado character varying(3) NOT NULL,
    evidencia text,
    hallazgo text,
    justificacion text,
    impacto integer,
    probabilidad integer,
    riesgo character varying(5),
    agravante character varying(200),
    recomendacion text,
    responsable character varying(120),
    horizonte character varying(20)
);


ALTER TABLE public.resultado_control OWNER TO pims;

--
-- Name: resultado_control_id_seq; Type: SEQUENCE; Schema: public; Owner: pims
--

CREATE SEQUENCE public.resultado_control_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.resultado_control_id_seq OWNER TO pims;

--
-- Name: resultado_control_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: pims
--

ALTER SEQUENCE public.resultado_control_id_seq OWNED BY public.resultado_control.id;


--
-- Name: seguimiento_plan; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.seguimiento_plan (
    id integer NOT NULL,
    plan_id integer NOT NULL,
    ts timestamp with time zone,
    fecha date,
    contencion_ejecutada boolean,
    evidencias json,
    medicion text,
    comentario text,
    procesamiento character varying(12),
    estado_anterior character varying(12),
    estado_resultante character varying(12),
    dictamen text
);


ALTER TABLE public.seguimiento_plan OWNER TO pims;

--
-- Name: seguimiento_plan_id_seq; Type: SEQUENCE; Schema: public; Owner: pims
--

CREATE SEQUENCE public.seguimiento_plan_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.seguimiento_plan_id_seq OWNER TO pims;

--
-- Name: seguimiento_plan_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: pims
--

ALTER SEQUENCE public.seguimiento_plan_id_seq OWNED BY public.seguimiento_plan.id;


--
-- Name: tratamiento; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.tratamiento (
    id integer NOT NULL,
    organizacion_id integer NOT NULL,
    nombre character varying(200) NOT NULL,
    finalidad text,
    titulares character varying(300),
    categorias_datos text,
    datos_sensibles boolean,
    base_legal character varying(300),
    encargados character varying(300),
    transferencia_internacional boolean,
    conservacion character varying(200),
    sistema character varying(200),
    inscrito_rnpdp character varying(20)
);


ALTER TABLE public.tratamiento OWNER TO pims;

--
-- Name: tratamiento_id_seq; Type: SEQUENCE; Schema: public; Owner: pims
--

CREATE SEQUENCE public.tratamiento_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.tratamiento_id_seq OWNER TO pims;

--
-- Name: tratamiento_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: pims
--

ALTER SEQUENCE public.tratamiento_id_seq OWNED BY public.tratamiento.id;


--
-- Name: traza_agente; Type: TABLE; Schema: public; Owner: pims
--

CREATE TABLE public.traza_agente (
    id integer NOT NULL,
    evaluacion_id integer NOT NULL,
    ts timestamp with time zone,
    agente character varying(30),
    tipo character varying(20),
    nombre character varying(80),
    entrada text,
    salida text
);


ALTER TABLE public.traza_agente OWNER TO pims;

--
-- Name: traza_agente_id_seq; Type: SEQUENCE; Schema: public; Owner: pims
--

CREATE SEQUENCE public.traza_agente_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.traza_agente_id_seq OWNER TO pims;

--
-- Name: traza_agente_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: pims
--

ALTER SEQUENCE public.traza_agente_id_seq OWNED BY public.traza_agente.id;


--
-- Name: accion id; Type: DEFAULT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.accion ALTER COLUMN id SET DEFAULT nextval('public.accion_id_seq'::regclass);


--
-- Name: evaluacion id; Type: DEFAULT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.evaluacion ALTER COLUMN id SET DEFAULT nextval('public.evaluacion_id_seq'::regclass);


--
-- Name: evidencia id; Type: DEFAULT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.evidencia ALTER COLUMN id SET DEFAULT nextval('public.evidencia_id_seq'::regclass);


--
-- Name: organizacion id; Type: DEFAULT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.organizacion ALTER COLUMN id SET DEFAULT nextval('public.organizacion_id_seq'::regclass);


--
-- Name: plan_accion id; Type: DEFAULT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.plan_accion ALTER COLUMN id SET DEFAULT nextval('public.plan_accion_id_seq'::regclass);


--
-- Name: resultado_control id; Type: DEFAULT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.resultado_control ALTER COLUMN id SET DEFAULT nextval('public.resultado_control_id_seq'::regclass);


--
-- Name: seguimiento_plan id; Type: DEFAULT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.seguimiento_plan ALTER COLUMN id SET DEFAULT nextval('public.seguimiento_plan_id_seq'::regclass);


--
-- Name: tratamiento id; Type: DEFAULT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.tratamiento ALTER COLUMN id SET DEFAULT nextval('public.tratamiento_id_seq'::regclass);


--
-- Name: traza_agente id; Type: DEFAULT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.traza_agente ALTER COLUMN id SET DEFAULT nextval('public.traza_agente_id_seq'::regclass);


--
-- Data for Name: accion; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.accion (id, plan_id, descripcion, responsable, plazo_dias, evidencia_cierre, evidencia_presentada, fecha_cierre, estado) FROM stdin;
1	1	Solicitar al Rectorado y Secretaría General la resolución o acta formal de designación del Oficial de Datos Personales y sus funciones.	Secretaría General	30	Copia de la Resolución Rectoral de designación del Oficial de Datos Personales.		\N	Abierta
2	1	Verificar el alcance del nombramiento, líneas de reporte a la alta dirección y asignación de funciones del Oficial de Datos.	Oficial de datos	45	Informe de validación de funciones del Oficial de Datos Personales.		\N	Abierta
3	2	Elaborar el procedimiento formal de gestión de incidentes de seguridad con datos personales que incluya niveles de gravedad y plazos de notificación a la ANPD.	Oficina de TI	45	Documento del procedimiento de gestión de incidentes de datos personales redactado.		\N	Abierta
4	2	Obtener la aprobación formal del procedimiento e implementarlo operativamente.	Asesoría Jurídica	75	Resolución de aprobación y protocolo difundido a los equipos correspondientes.		\N	Abierta
5	3	Recopilar evidencia documental o registros existentes sobre la recepción y atención de solicitudes de derechos ARCO en la universidad	Secretaría General	30	Informe de recopilación de solicitudes ARCO atendidas y canales actuales		\N	Abierta
6	3	Reevaluar el control D1 para determinar si cumple con los requisitos normativos del Reglamento de la Ley 29733	Oficial de datos	45	Ficha de reevaluación del control D1		\N	Abierta
7	4	Recopilar constancias de inscripción o solicitudes de trámite ante la ANPD para los bancos de datos de estudiantes, docentes, egresados y postulantes (T1, T2, T3, T4)	Secretaría General	30	Informe de búsqueda de registros o constancias emitidas por la ANPD		\N	Abierta
8	4	Reevaluar el control G4 verificando la cobertura y actualización del registro de bancos de datos institucionales	Oficial de datos	45	Ficha de reevaluación del control G4		\N	Abierta
9	5	Recopilar evidencia documental o capturas de pantalla de los avisos de privacidad vigentes en plataformas y formularios de recolección (T1, T4, T5)	Oficina de TI	30	Documento de compilación de avisos de privacidad recopilados		\N	Abierta
10	5	Reevaluar el control L4 comparando los avisos existentes con los requisitos del Art. 18 de la Ley 29733	Oficial de datos	45	Ficha de reevaluación del control L4		\N	Abierta
11	6	Recopilar los contratos y acuerdos de nivel de servicio (SLA) vigentes con proveedores de plataformas académicas y de investigación (T5)	Logística	30	Expediente de contratos recopilados de proveedores de T5		\N	Abierta
12	6	Reevaluar el control R1 verificando la presencia de cláusulas del Art. 30 de la Ley 29733 en los contratos recopilados	Asesoría Jurídica	45	Ficha de reevaluación del control R1		\N	Abierta
13	7	Elaborar la propuesta de Política de Protección de Datos Personales de la universidad alineada con la Ley 29733 y la norma ISO/IEC 27701	Oficial de datos	60	Documento del proyecto de Política de PDP formalizado		\N	Abierta
14	7	Aprobar mediante resolución de la alta dirección la Política de PDP y difundirla a través del portal web institucional	Alta dirección	90	Resolución directiva de aprobación y enlace web de publicación		\N	Abierta
15	8	Diseñar el plan anual de capacitación en protección de datos personales con contenidos adaptados a los roles administrativos y docentes	Recursos Humanos	60	Documento del Plan Anual de Capacitación aprobado con sílabo y fechas		\N	Abierta
16	8	Ejecutar la primera jornada de capacitación obligatoria y registrar la asistencia e instructivos entregados al personal	Oficial de datos	120	Registros de asistencia firmados y material de capacitación archivado		\N	Abierta
17	9	Establecer la matriz de accesos por roles (mínimo privilegio) y el procedimiento de revisión trimestral para los sistemas T1, T2 y T5	Oficina de TI	90	Matriz de accesos aprobada y acta del primer control trimestral de usuarios		\N	Abierta
18	9	Configurar y verificar el cifrado en almacenamiento/tránsito, la retención de logs de acceso a datos y las pruebas de restauración de copias de respaldo	Oficina de TI	120	Informe técnico con evidencias de cifrado, logs de auditoría y acta de prueba de restauración		\N	Abierta
19	10	Recopilar los inventarios o listados de tratamiento de datos existentes en las distintas áreas de la universidad	Oficial de datos	45	Documento compilado de inventarios de datos personales recopilados		\N	Abierta
20	10	Reevaluar el control G3 contrastando la información recopilada con el estándar de registro de tratamientos PIMS	Oficial de datos	60	Ficha de reevaluación del control G3		\N	Abierta
21	11	Recopilar estudios de riesgo, análisis de seguridad o evaluaciones previas efectuadas a la plataforma de investigación T5	Oficina de TI	45	Informe de antecedentes de evaluación de riesgos en T5		\N	Abierta
22	11	Reevaluar el control G7 determinando si la plataforma T5 requiere una Evaluación de Impacto en la Privacidad (EIP/PIA) formal	Oficial de datos	60	Ficha de reevaluación del control G7		\N	Abierta
23	12	Recopilar la tabla de retención documental y actas de baja o eliminación de archivos aplicadas a egresados y postulantes (T3, T4)	Archivo Central	45	Compilado de reglas de retención y actas de eliminación existentes		\N	Abierta
24	12	Reevaluar el control M3 evaluando el cumplimiento de la política de conservación y eliminación segura según el Art. 8 de la Ley 29733	Oficial de datos	60	Ficha de reevaluación del control M3		\N	Abierta
25	13	Recopilar copias físicas y digitales de los formularios de solicitud de trámites de estudiantes y postulantes (T1, T4)	Secretaría Académica	45	Expediente muestral de formularios de recolección de datos		\N	Abierta
26	13	Reevaluar el control M1 determinando si los campos solicitados cumplen con el principio de minimización del Art. 7 de la Ley 29733	Oficial de datos	60	Ficha de reevaluación del control M1		\N	Abierta
27	14	Recopilar la fundamentación legal y formatos de consentimiento utilizados en actividades con egresados e investigación (T3, T5)	Asesoría Jurídica	45	Informe sobre la base legal y mecanismos de consentimiento vigentes		\N	Abierta
28	14	Reevaluar los controles L2 y L3 constatando el cumplimiento de las condiciones del consentimiento según los Art. 5, 13 y 14 de la Ley 29733	Oficial de datos	60	Ficha de reevaluación de los controles L2 y L3		\N	Abierta
29	15	Recopilar la información sobre la ubicación física de servidores en la nube y acuerdos internacionales aplicables a la plataforma T5	Oficina de TI	45	Informe técnico de flujos internacionales de datos en T5		\N	Abierta
30	15	Reevaluar el control R2 verificando si las transferencias cumplen con los requisitos de nivel adecuado o autorización según los Art. 11 y 15 de la Ley 29733	Oficial de datos	60	Ficha de reevaluación del control R2		\N	Abierta
\.


--
-- Data for Name: control; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.control (id, bloque, dominio, nombre, ambito, evidencia_esperada, iso, ley) FROM stdin;
G1	C	G	Política de protección de datos personales aprobada por la dirección y comunicada	Org	Política firmada, fecha, difusión	5.2, 5.3, 6.2.1.1	Art. 9, 28
G2	C	G	Responsable u oficial de datos personales designado, con funciones definidas	Org	Designación formal, funciones	6.3.1.1	Regl. (oficial de datos personales)
G3	C	G	Registro/inventario de tratamientos actualizado	Org	Registro con finalidad, datos, plazos, destinatarios	A.7.2.8	Art. 29, 34
G4	C	G	Bancos de datos inscritos en el Registro Nacional de Protección de Datos Personales	Org	Constancia de inscripción por banco	— (requisito local)	Art. 29, 34
G5	C	G	Capacitación y concienciación del personal en protección de datos	Org	Plan, registros de asistencia	6.4.2.2	Art. 9, 16
G6	C	G	Gestión de incidentes con datos personales y notificación a la Autoridad y titulares	Org	Procedimiento, registro de incidentes	6.13.1.1, 6.13.1.5	Art. 16; Regl. (notificación de incidentes)
G7	C	G	Evaluación de impacto en la privacidad para tratamientos de alto riesgo	Org	EIPD documentadas	A.7.2.5	Regl. (evaluación de impacto)
G8	C	G	Privacidad desde el diseño y por defecto en nuevos proyectos/sistemas	Org	Checklist en gestión de cambios	7.4, A.7.4.1–A.7.4.4	Regl. (privacidad por diseño)
L1	C	L	Finalidad determinada, explícita y lícita, documentada	Trat	Registro de tratamiento	A.7.2.1	Art. 4, 6
L2	C	L	Base de legitimación identificada (consentimiento o excepción del Art. 14)	Trat	Registro de tratamiento	A.7.2.2	Art. 13, 14
L3	C	L	Consentimiento previo, informado, expreso e inequívoco, registrado; por escrito para datos sensibles	Trat	Formularios, logs, firmas	A.7.2.3, A.7.2.4	Art. 5, 13.5, 13.6
L4	C	L	Información al titular (aviso de privacidad) con el contenido mínimo legal	Trat	Aviso publicado en el punto de recolección	A.7.3.2, A.7.3.3	Art. 18
D1	C	D	Procedimiento para atender solicitudes ARCO dentro de plazo	Org	Procedimiento, canal, registro de solicitudes	A.7.3.1, A.7.3.6, A.7.3.8, A.7.3.9	Art. 19–22, 24; Regl.
D2	C	D	Mecanismo para revocar el consentimiento y oponerse al tratamiento	Trat	Opción de baja, formulario	A.7.3.4, A.7.3.5	Art. 13, 22
D3	C	D	Control de decisiones basadas únicamente en tratamiento automatizado	Trat	Evaluación, intervención humana	A.7.3.10	Art. 23
D4	C	D	Comunicación de rectificaciones/supresiones a terceros destinatarios	Org	Procedimiento	A.7.3.7	Art. 20
M1	C	M	Recolección limitada a lo adecuado, relevante y no excesivo	Trat	Revisión de formularios/campos	A.7.4.1, A.7.4.2, A.7.4.4	Art. 7
M2	C	M	Datos exactos y actualizados	Trat	Procedimiento de actualización	A.7.4.3	Art. 8
M3	C	M	Plazos de conservación definidos y eliminación/anonimización segura	Trat	Política de retención, actas de eliminación	A.7.4.5, A.7.4.7, A.7.4.8	Art. 8
M4	C	M	Control de archivos temporales y copias	Trat	Procedimiento de borrado	A.7.4.6	Art. 9, 16
R1	C	R	Contrato con cada encargado con cláusulas de protección de datos	Trat	Contratos/adendas	A.7.2.6, 6.12.1.2	Art. 30
R2	C	R	Flujo transfronterizo con nivel adecuado o garantías/consentimiento	Trat	Análisis del país destino, cláusulas	A.7.5.1, A.7.5.2	Art. 11, 15
R3	C	R	Registro de transferencias y comunicaciones a terceros	Org	Registro	A.7.5.3, A.7.5.4	Art. 18; Regl.
R4	C	R	Corresponsables identificados con acuerdo de responsabilidades	Trat	Acuerdo	A.7.2.7	Art. 28
S1	C	S	Control de acceso por perfiles y mínimo privilegio	Trat	Matriz de accesos, revisiones	6.6.1.2, 6.6.2.1, 6.6.2.2	Art. 9, 16
S2	C	S	Cifrado en almacenamiento y transmisión según sensibilidad	Trat	Configuraciones, políticas	6.7.1.1, A.7.4.9	Art. 16
S3	C	S	Compromisos de confidencialidad del personal y terceros	Org	Cláusulas/NDA	6.4.1.2, 6.10.2.4	Art. 17
S4	C	S	Copias de respaldo, registros de acceso (logs) y medidas físicas	Trat	Política de respaldo, logs	6.8, 6.9.3.1, 6.9.4.1	Art. 16
E1	E	E	Contrato con el cliente que define objeto, finalidad e instrucciones	Org	Contratos	B.8.2.1, B.8.2.2	Art. 30
E2	E	E	Tratamiento solo según instrucciones; sin uso propio ni marketing	Org	Políticas internas, controles	B.8.2.2, B.8.2.3	Art. 30
E3	E	E	Aviso al cliente si una instrucción infringe la normativa	Org	Procedimiento	B.8.2.4	Art. 30
E4	E	E	Apoyo al cliente en ARCO, EIPD e incidentes	Org	Procedimientos de asistencia	B.8.2.5, B.8.3.1	Art. 30
E5	E	E	Registros del tratamiento realizado por encargo	Org	Registro	B.8.2.6	Art. 30
E6	E	E	Devolución o eliminación de los datos al finalizar el servicio	Org	Actas de devolución/eliminación	B.8.4.2	Art. 30
E7	E	E	Control de subencargados (autorización previa, aviso de cambios)	Org	Lista de subencargados, autorizaciones	B.8.5.6–B.8.5.8	Art. 30
E8	E	E	Transferencias y divulgaciones solo autorizadas; aviso de requerimientos de autoridades	Org	Registro, procedimiento	B.8.5.1–B.8.5.5	Art. 15, 30
\.


--
-- Data for Name: evaluacion; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.evaluacion (id, organizacion_id, origen, informe_origen, fecha_inicio, estado, fase_detalle, creado, finalizado, indice_global, indice_dominios, confianza, resumen, limitaciones, resumen_plan, validacion, error, tokens_entrada, tokens_salida) FROM stdin;
1	1	importado	Informe de evaluación de Priva – NovaSalud (P1-informe.md)	2026-11-05	pendiente		2026-11-05 18:14:58.237322+00	\N	12.1	{}	\N				{}	\N	0	0
2	2	importado	Informe de evaluación de Priva – NovaSalud (P1-informe.md)	2026-11-05	error	Cuota del plan gratuito agotada (429). Espere unos minutos o hasta el día siguiente. Detalle: Error code: 429	2026-11-05 18:28:50.980026+00	\N	12.1	{}	\N				{}	Cuota del plan gratuito agotada (429). Espere unos minutos o hasta el día siguiente. Detalle: Error code: 429	3370	11
3	3	importado	Gestión Académica de Estudiantes	2026-11-05	completada	Plan de acciones correctivas listo para seguimiento	2026-11-05 20:35:55.392107+00	2026-11-12 20:16:41.881397+00	\N	{}	\N			El plan de acciones correctivas del ciclo #3 cubre la totalidad de las 16 brechas identificadas en la evaluación PIMS de la Universidad Nacional de San Agustín (UNSA). Las causas raíz más frecuentes corresponden a la falta de gobernanza y formalización documental específica en protección de datos (categorías Documentación, Tecnología y Personas), priorizándose la contención y remediación de controles críticos. La dependencia crítica transversal del plan radica en la designación formal del Oficial de Datos Personales (AC-01), rol del cual dependen la articulación institucional, la aprobación de la Política de PDP (AC-07), la implementación del procedimiento de incidentes (AC-02) y la formalización de las verificaciones de los derechos ARCO y registro de bancos de datos.	{"plan": {"ok": true, "brechas_sin_plan": [], "se_sin_verificacion": []}}	\N	270217	4988
\.


--
-- Data for Name: evidencia; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.evidencia (id, organizacion_id, titulo, tipo, contenido, creado) FROM stdin;
1	1	Contrato de licencia MediCloud	declaración	Contrato comercial sin cláusulas de protección de datos. 25 personas de admisión con lectura de la HC completa. Cifrado en reposo por el proveedor. Respaldos diarios.	2026-11-05 18:14:57.925608+00
2	1	Formulario de citas	declaración	Casilla premarcada: 'Acepto la política de privacidad y recibir promociones'.	2026-11-05 18:14:57.925614+00
3	1	Marketing	declaración	Sin opción de baja en WhatsApp; enlace 'desuscribirse' en el correo.	2026-11-05 18:14:57.925615+00
4	1	Constancia de inscripción banco 'Pacientes'	declaración	Banco 'Pacientes' inscrito; banco 'Trabajadores' no inscrito.	2026-11-05 18:14:57.925617+00
5	2	Contrato de licencia MediCloud	declaración	Contrato comercial sin cláusulas de protección de datos. 25 personas de admisión con lectura de la HC completa. Cifrado en reposo por el proveedor. Respaldos diarios.	2026-11-05 18:28:50.962008+00
6	2	Formulario de citas	declaración	Casilla premarcada: 'Acepto la política de privacidad y recibir promociones'.	2026-11-05 18:28:50.962013+00
7	2	Marketing	declaración	Sin opción de baja en WhatsApp; enlace 'desuscribirse' en el correo.	2026-11-05 18:28:50.962014+00
8	2	Constancia de inscripción banco 'Pacientes'	declaración	Banco 'Pacientes' inscrito; banco 'Trabajadores' no inscrito.	2026-11-05 18:28:50.962014+00
\.


--
-- Data for Name: organizacion; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.organizacion (id, nombre, sector, tamano, rol, alcance, descripcion, creado) FROM stdin;
1	NovaSalud Clínicas S.A.C. (ficticia)	Salud privada	3 sedes, 180 trabajadores, ~25 000 pacientes activos	responsable	Toda la organización	Clínica con consulta externa, laboratorio y odontología en Lima. No hay oficial de datos personales; el jefe de TI 've el tema'. Capacitación limitada a una charla de inducción. No se han realizado evaluaciones de impacto. Solicitudes ARCO llegan al correo de recepción sin procedimiento (2025: 12 recibidas, 4 sin respuesta). Laptops sin cifrar; en marzo de 2026 robaron una laptop con exportaciones Excel de pacientes y no se notificó a la Autoridad ni a los pacientes. Política de privacidad web: plantilla genérica de 2019 sin destinatarios, transferencias ni plazos de conservación.	2026-11-05 18:14:57.920402+00
2	NovaSalud Clínicas S.A.C. (ficticia)	Salud privada	3 sedes, 180 trabajadores, ~25 000 pacientes activos	responsable	Toda la organización	Clínica con consulta externa, laboratorio y odontología en Lima. No hay oficial de datos personales; el jefe de TI 've el tema'. Capacitación limitada a una charla de inducción. No se han realizado evaluaciones de impacto. Solicitudes ARCO llegan al correo de recepción sin procedimiento (2025: 12 recibidas, 4 sin respuesta). Laptops sin cifrar; en marzo de 2026 robaron una laptop con exportaciones Excel de pacientes y no se notificó a la Autoridad ni a los pacientes. Política de privacidad web: plantilla genérica de 2019 sin destinatarios, transferencias ni plazos de conservación.	2026-11-05 18:28:50.953715+00
3	Unsa	Educación Superior Universitaria	Grande	responsable	Regional y Nacional	- Gestión y almacenamiento de datos personales de estudiantes, docentes, egresados y personal administrativo.\r\n- Control de acceso a sistemas institucionales mediante credenciales de usuario.\r\n- Publicación de políticas y normativas institucionales relacionadas con el uso de tecnologías de información.\r\n- Atención de solicitudes académicas y administrativas que involucran tratamiento de datos personales.\r\n- Implementación de medidas de seguridad para proteger la información institucional.\r\n- Gestión de incidentes informáticos a través de las áreas responsables de tecnologías de información.\r\n- Capacitación y orientación sobre el uso adecuado de recursos tecnológicos institucionales.\r\n- Administración de plataformas académicas, administrativas y de investigación.	2026-11-05 20:34:58.270963+00
\.


--
-- Data for Name: plan_accion; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.plan_accion (id, evaluacion_id, codigo, tipo, titulo, riesgo, causa_categoria, causa, porques, contencion, contencion_dias, indicador, meta, metodo, verificacion_dias, dependencias, estado, version, contencion_ejecutada, fecha_cierre, fecha_eficacia, medicion, dictamen, historial) FROM stdin;
1	3	AC-01	verificacion	Verificación de la designación formal del Oficial de Datos Personales (G2)	Alto	\N		[]		\N	Porcentaje de formalización de la designación del Oficial de Datos Personales	100% formalizado con resolución institucional y funciones asignadas	Revisión documental de actos administrativos emitidos por el Rectorado	30		Abierta	1	\N	\N	\N			[]
2	3	AC-02	correctiva	Implementación del procedimiento de gestión de incidentes con datos personales (G6)	Alto	Procedimiento	Inexistencia de un procedimiento institucional que articule la respuesta técnica de TI con las obligaciones legales de notificación de incidentes a la ANPD y a los titulares de datos según la Ley 29733.	["\\u00bfPor qu\\u00e9 los incidentes no contemplan la notificaci\\u00f3n a la ANPD ni a los titulares? Porque el protocolo actual solo aborda la continuidad t\\u00e9cnica de TI.", "\\u00bfPor qu\\u00e9 el protocolo solo aborda la continuidad t\\u00e9cnica? Porque no se incluy\\u00f3 la perspectiva legal y reglamentaria de datos personales en el dise\\u00f1o del procedimiento.", "\\u00bfPor qu\\u00e9 falt\\u00f3 la perspectiva legal y reglamentaria? Porque no se articularon los requisitos del Reglamento de la Ley 29733 entre TI y Asesor\\u00eda Jur\\u00eddica."]	Emitir una directiva provisional de reporte inmediato de incidentes de seguridad de datos personales a Asesoría Jurídica dentro de las 24 horas de detectados.	7	Cumplimiento del protocolo de notificación de incidentes de datos personales	100% de incidentes categorizados y reportados en el plazo reglamentario	Simulacro de brecha de datos y verificación del flujo de notificación y registros	60		Abierta	1	\N	\N	\N			[]
3	3	AC-03	verificacion	Verificación del procedimiento de atención de derechos ARCO	Alto	\N		[]		\N	Porcentaje de evidencias de atención ARCO recopiladas y evaluadas	100% de canales y solicitudes identificados y reevaluados		60		Abierta	1	\N	\N	\N			[]
4	3	AC-04	verificacion	Verificación de inscripción de bancos de datos en el RNPDP	Alto	\N		[]		\N	Porcentaje de bancos de datos con estado de inscripción verificado	100% de bancos de datos (T1, T2, T3, T4) reevaluados		60		Abierta	1	\N	\N	\N			[]
5	3	AC-05	verificacion	Verificación de avisos de privacidad en plataformas de recolección	Alto	\N		[]		\N	Porcentaje de puntos de recolección evaluados sobre cumplimiento del contenido mínimo legal	100% de puntos de recolección (T1, T4, T5) verificados		60		Abierta	1	\N	\N	\N			[]
6	3	AC-06	verificacion	Verificación de cláusulas de protección de datos en contratos de encargados	Alto	\N		[]		\N	Porcentaje de contratos de proveedores de plataformas T5 verificados	100% de contratos T5 evaluados conforme al Art. 30 de la Ley 29733		60		Abierta	1	\N	\N	\N			[]
7	3	AC-07	correctiva	Elaboración y aprobación de la Política de Protección de Datos Personales	Medio	Documentación	La organización no cuenta con una política de protección de datos personales formalizada porque las normativas existentes se limitan al uso general de TI sin considerar los requisitos legales y normativos específicos de privacidad.	["\\u00bfPor qu\\u00e9 no se dispone de una pol\\u00edtica de protecci\\u00f3n de datos personales aprobada? Porque solo existen normativas sobre uso de tecnolog\\u00edas de informaci\\u00f3n.", "\\u00bfPor qu\\u00e9 solo hay pol\\u00edticas de TI? Porque no se redact\\u00f3 un documento espec\\u00edfico de protecci\\u00f3n de datos para la gesti\\u00f3n institucional.", "\\u00bfPor qu\\u00e9 no se redact\\u00f3? Porque no se definieron formalmente los requerimientos de gobernanza PIMS en la direcci\\u00f3n.", "\\u00bfPor qu\\u00e9 no se definieron los requerimientos PIMS? Porque la alta direcci\\u00f3n no hab\\u00eda establecido la obligatoriedad de la pol\\u00edtica institucional de privacidad."]	No requiere: La ausencia de política formal no genera exposición inmediata de datos, pero requiere formalización para guiar las operaciones.	\N	Porcentaje de publicación e implementación de la Política de Protección de Datos Personales	100% de la política aprobada y publicada oficialmente		90		Abierta	1	\N	\N	\N			[]
8	3	AC-08	correctiva	Plan anual de capacitación y concientización en protección de datos personales	Medio	Personas	Las actividades de capacitación institucionales se enfocan exclusivamente en el uso operativo de TI sin incluir formación en protección de datos personales ni en deberes de confidencialidad.	["\\u00bfPor qu\\u00e9 no hay capacitaci\\u00f3n en protecci\\u00f3n de datos? Porque los programas actuales solo abordan el uso de recursos tecnol\\u00f3gicos.", "\\u00bfPor qu\\u00e9 solo abordan el uso de recursos tecnol\\u00f3gicos? Porque no se dise\\u00f1aron m\\u00f3dulos espec\\u00edficos sobre normativa de datos personales.", "\\u00bfPor qu\\u00e9 no se dise\\u00f1aron los m\\u00f3dulos? Porque Recursos Humanos no contaba con el plan de competencias normativas ni el apoyo t\\u00e9cnico del Oficial de datos.", "\\u00bfPor qu\\u00e9 no se solicit\\u00f3 la capacitaci\\u00f3n? Porque no se hab\\u00edan identificado formalmente los riesgos de privacidad derivados del factor humano."]	No requiere: Las actividades de concientización son continuas y no generan una exposición de datos en un instante específico.	\N	Porcentaje de personal con rol clave capacitado en protección de datos personales	Al menos 80% del personal administrativo y docente capacitado		90		Abierta	1	\N	\N	\N			[]
9	3	AC-09	correctiva	Implementación de controles de seguridad técnica (accesos, cifrado, logs y respaldos)	Medio	Tecnología	Falta de procedimientos técnicos formalizados para la gestión de accesos, cifrado y trazabilidad de datos personales en la infraestructura de TI.	["\\u00bfPor qu\\u00e9 no hay matriz de perfiles ni evidencia de cifrado y logs de PDP? Porque las operaciones de TI aplican controles est\\u00e1ndar sin especificaci\\u00f3n de privacidad.", "\\u00bfPor qu\\u00e9 no hay especificaci\\u00f3n de privacidad en TI? Porque no exist\\u00eda una norma t\\u00e9cnica interna de seguridad de datos personales.", "\\u00bfPor qu\\u00e9 no exist\\u00eda una norma t\\u00e9cnica interna? Porque no se hab\\u00edan trasladado los requisitos del Art. 16 de la Ley 29733 al est\\u00e1ndar de TI.", "\\u00bfPor qu\\u00e9 no se trasladaron los requisitos? Porque faltaba articulaci\\u00f3n entre la gesti\\u00f3n de TI y la gobernanza de protecci\\u00f3n de datos."]	No requiere: Los sistemas cuentan con controles de acceso por credenciales y medidas básicas de TI; se requiere formalizar e implementar los controles avanzados sin interrumpir la operación.	\N	Porcentaje de controles de seguridad técnica (perfiles, cifrado, logs y respaldos) implementados y auditados	100% de medidas técnicas de seguridad verificadas e implementadas en T1, T2 y T5		90		Abierta	1	\N	\N	\N			[]
10	3	AC-10	verificacion	Verificación del registro e inventario de tratamientos de datos personales	Medio	\N		[]		\N	Porcentaje de tratamientos de datos verificados en el inventario institucional	100% de los tratamientos institucionales registrados e inventariados		90		Abierta	1	\N	\N	\N			[]
11	3	AC-11	verificacion	Verificación de evaluaciones de impacto en la privacidad para tratamientos de investigación	Medio	\N		[]		\N	Porcentaje de sistemas de investigación evaluados en cuanto a impacto en la privacidad	100% del sistema T5 reevaluado respecto a la necesidad de PIA		90		Abierta	1	\N	\N	\N			[]
12	3	AC-12	verificacion	Verificación de plazos de conservación y eliminación de datos personales	Medio	\N		[]		\N	Porcentaje de procesos de conservación y eliminación de datos reevaluados	100% de los tratamientos T3 y T4 reevaluados		90		Abierta	1	\N	\N	\N			[]
13	3	AC-13	verificacion	Verificación del principio de minimización en formularios de recolección	Medio	\N		[]		\N	Porcentaje de formularios institucionales reevaluados sobre minimización de datos	100% de los formularios de T1 y T4 reevaluados		90		Abierta	1	\N	\N	\N			[]
15	3	AC-15	verificacion	Verificación de flujos transfronterizos de datos personales	Medio	\N		[]		\N	Porcentaje de transferencias internacionales de datos verificadas	100% de los flujos transfronterizos en T5 reevaluados		90		Abierta	1	\N	\N	\N			[]
14	3	AC-14	verificacion	Verificación de legitimación legal y consentimiento en tratamientos no académicos	Medio	\N		[]		\N	Porcentaje de tratamientos no académicos con legitimación y consentimiento verificados	100% de tratamientos T3 y T5 evaluados		90		Abierta	1	\N	\N	\N			[]
\.


--
-- Data for Name: plan_brecha; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.plan_brecha (plan_id, resultado_id) FROM stdin;
1	51
2	53
3	55
4	52
5	54
6	56
7	59
8	60
9	57
9	58
10	61
11	62
12	63
13	64
14	65
15	66
\.


--
-- Data for Name: resultado_control; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.resultado_control (id, evaluacion_id, control_id, codigo_origen, controles_txt, tratamiento_txt, tratamiento_id, estado, evidencia, hallazgo, justificacion, impacto, probabilidad, riesgo, agravante, recomendacion, responsable, horizonte) FROM stdin;
1	1	L1	B1	L1, M1	T6	\N	NC	Según informe de origen	Cámara en el vestidor del laboratorio (T6)		\N	\N	Alto		Retirar o reorientar de inmediato la cámara del vestidor; suprimir las grabaciones de esa zona; revisar la ubicación de las 40 cámaras con criterio de proporcionalidad	Gerencia general + Seguridad + Oficial de datos	0–3 meses (inmediat…
2	1	R1	B2	R1	T1, T4	\N	NC	Según informe de origen	MediCloud sin contrato de encargo; nómina con solo confidencialidad general (T1, T4)		\N	\N	Alto		Firmar adendas de encargo con contenido mínimo del Art. 30: objeto, finalidad, instrucciones, medidas de seguridad, confidencialidad, subencargo, devolución/eliminación, apoyo en incidentes y ARCO	Legal + Compras + Oficial de datos	0–3 meses
3	1	R2	B3	R2	T1	\N	NC	Según informe de origen	HC alojadas en EE. UU. sin análisis ni garantías (T1); flujos probables en T3 y T5		\N	\N	Alto		Documentar el análisis de nivel de protección de EE. UU. y las garantías del proveedor (o consentimiento, si corresponde); informar el flujo en el aviso; evaluar alojamiento local	Oficial de datos + Legal + TI	0–3 meses
4	1	S1	B4	S1	T1	\N	NC	Según informe de origen	25 personas de admisión acceden a la HC completa (T1)		\N	\N	Alto		Definir perfiles por rol en MediCloud (admisión solo datos administrativos), matriz de accesos y revisión trimestral	TI + Dirección médica	0–3 meses
5	1	M4	B5	M4, S2	T1	\N	NC	Según informe de origen	Exportaciones de pacientes en laptops sin cifrar (T1)		\N	\N	Alto		Cifrar todas las laptops; prohibir exportaciones a Excel salvo autorización y con borrado posterior; habilitar DLP o bloqueo de descargas en MediCloud	TI	0–3 meses
6	1	L2	B6	L2, L3	T2, T3	\N	NC	Según informe de origen	Consentimiento premarcado y agrupado; marketing a toda la base (T2, T3)		\N	\N	Alto		Separar la aceptación del aviso del consentimiento para promociones con casilla desmarcada; registrar fecha y versión; suspender envíos a quien no haya dado consentimiento válido	Marketing + TI web + Oficial de datos	0–3 meses
7	1	M1	B7	M1	T2	\N	NC	Según informe de origen	Formulario de citas pide estado civil, ocupación e ingresos (T2)		\N	\N	Alto		Reducir el formulario a nombre, DNI, fecha de nacimiento y contacto; eliminar los datos excesivos ya recolectados	TI web + Oficial de datos	0–3 meses
8	1	G6	B8	G6		\N	NC	Según informe de origen	Incidente de marzo de 2026 no notificado; sin procedimiento		\N	\N	Alto		Aprobar procedimiento de gestión de incidentes con registro y notificación a la ANPD y a los titulares en el plazo del Reglamento (verificar); evaluar con asesoría legal el tratamiento del incidente de marzo	Oficial de datos + TI + Legal	0–3 meses
9	1	G2	B9	G2		\N	NC	Según informe de origen	Sin oficial de datos personales		\N	\N	Alto		Designar formalmente al oficial de datos personales con funciones, recursos y reporte a la gerencia	Gerencia general	0–3 meses
10	1	G4	B10	G4		\N	NC	Según informe de origen	Banco "Trabajadores" no inscrito; Postulantes y Videovigilancia sin dato		\N	\N	Alto		Inscribir "Trabajadores" y, tras confirmarlo, "Postulantes" y "Videovigilancia"; actualizar la inscripción de "Pacientes" (finalidades y flujo a EE. UU.)	Oficial de datos	0–3 meses
11	1	G7	B11	G7		\N	NC	Según informe de origen	Sin EIPD para tratamientos de alto riesgo		\N	\N	Alto		Elaborar EIPD de T1 (HC en la nube extranjera) y T6 (videovigilancia)	Oficial de datos + TI	0–3 meses
12	1	G8	B12	G8		\N	NC	Según informe de origen	Configuraciones por defecto contrarias a la privacidad		\N	\N	Alto		Incluir un checklist de privacidad por diseño y por defecto en la gestión de cambios y en la compra de software	TI + Oficial de datos	0–3 meses
13	1	D1	B13	D1, D2		\N	NC	Según informe de origen	Sin procedimiento ARCO (4 de 12 sin respuesta en 2025); sin baja en WhatsApp		\N	\N	Alto		Aprobar procedimiento ARCO con canal dedicado, registro y control de plazos del Reglamento; añadir baja en WhatsApp; responder las solicitudes pendientes	Oficial de datos + Atención al cliente + Marketing	0–3 meses
14	1	L4	B14	L4		\N	NC	Según informe de origen	Política de privacidad genérica de 2019; carteles solo en la entrada		\N	\N	Alto		Actualizar el aviso con el contenido del Art. 18 (destinatarios, flujo a EE. UU., plazos, derechos) y publicarlo en cada punto de recolección; carteles en todas las zonas videovigiladas; aviso para trabajadores y postulantes	Oficial de datos + Comunicaciones	0–3 meses
15	1	M3	B15	M3		\N	NC	Según informe de origen	Sin plazos de conservación; CV desde 2018		\N	\N	Alto		Aprobar política de conservación con plazos por banco (incluida la normativa sectorial de HC); depurar CV antiguos con acta de eliminación	Oficial de datos + RR. HH.	0–3 meses
16	1	S3	B16	S3		\N	NC	Según informe de origen	Confidencialidad incompleta con terceros y personal		\N	\N	Alto		Incluir cláusulas de confidencialidad de datos en contratos de trabajo y con todos los proveedores	RR. HH. + Legal	0–3 meses
17	1	S2	B17	S2, S4		\N	SE	Según informe de origen	Cifrado en tránsito, logs y medidas físicas sin evidencia		\N	\N	Alto		Documentar cifrado en tránsito, registros de acceso a la HC con revisión periódica y medidas físicas	TI	0–3 meses
18	1	R3	B18	R3		\N	NC	Según informe de origen	Sin registro de transferencias		\N	\N	Alto		Llevar un registro de transferencias y comunicaciones a terceros, empezando por MediCloud	Oficial de datos	0–3 meses
19	1	L3	B19	L3	T1, T4	\N	SE	Según informe de origen	No se sabe cómo se obtiene el consentimiento escrito para datos de salud		\N	\N	Alto		Confirmar la base de legitimación de la HC y de los descansos médicos; si se requiere consentimiento, recabarlo por escrito y conservar la prueba	Dirección médica + RR. HH. + Oficial de datos	0–3 meses
20	1	G3	B20	G3		\N	NC	Según informe de origen	Sin inventario de tratamientos		\N	\N	Medio		Formalizar el inventario de la sección 2 como registro de tratamientos y mantenerlo actualizado	Oficial de datos	3–6 meses
21	1	G1	B21	G1		\N	NC	Según informe de origen	Sin política interna aprobada		\N	\N	Medio		Aprobar y difundir una política interna de protección de datos firmada por la gerencia	Gerencia general + Oficial de datos	3–6 meses
22	1	G5	B22	G5		\N	NC	Según informe de origen	Capacitación limitada a la inducción		\N	\N	Medio		Plan anual de capacitación por rol (admisión, médicos, marketing, RR. HH.) con registro de asistencia	RR. HH. + Oficial de datos	3–6 meses
23	1	D4	B23	D4		\N	NC	Según informe de origen	Sin comunicación de rectificaciones a terceros		\N	\N	Medio		Incluirlo en el procedimiento ARCO y en los contratos con encargados	Oficial de datos	3–6 meses
24	1	M2	B24	M2		\N	NC	Según informe de origen	Sin procedimiento de actualización de datos		\N	\N	Medio		Verificar datos en cada atención y depurar periódicamente la base de marketing	Admisión + Marketing	3–6 meses
25	1	D3	B25	D3	T3, T5	\N	SE	Según informe de origen	Posible perfilado o filtrado automatizado (T3, T5)		\N	\N	Medio		Confirmar si existe; si existe, garantizar intervención humana e informarlo	Marketing + RR. HH.	3–6 meses
26	2	L1	B1	L1, M1	T6	\N	NC	Según informe de origen	Cámara en el vestidor del laboratorio (T6)		\N	\N	Alto		Retirar o reorientar de inmediato la cámara del vestidor; suprimir las grabaciones de esa zona; revisar la ubicación de las 40 cámaras con criterio de proporcionalidad	Gerencia general + Seguridad + Oficial de datos	0–3 meses (inmediat…
27	2	R1	B2	R1	T1, T4	\N	NC	Según informe de origen	MediCloud sin contrato de encargo; nómina con solo confidencialidad general (T1, T4)		\N	\N	Alto		Firmar adendas de encargo con contenido mínimo del Art. 30: objeto, finalidad, instrucciones, medidas de seguridad, confidencialidad, subencargo, devolución/eliminación, apoyo en incidentes y ARCO	Legal + Compras + Oficial de datos	0–3 meses
28	2	R2	B3	R2	T1	\N	NC	Según informe de origen	HC alojadas en EE. UU. sin análisis ni garantías (T1); flujos probables en T3 y T5		\N	\N	Alto		Documentar el análisis de nivel de protección de EE. UU. y las garantías del proveedor (o consentimiento, si corresponde); informar el flujo en el aviso; evaluar alojamiento local	Oficial de datos + Legal + TI	0–3 meses
29	2	S1	B4	S1	T1	\N	NC	Según informe de origen	25 personas de admisión acceden a la HC completa (T1)		\N	\N	Alto		Definir perfiles por rol en MediCloud (admisión solo datos administrativos), matriz de accesos y revisión trimestral	TI + Dirección médica	0–3 meses
30	2	M4	B5	M4, S2	T1	\N	NC	Según informe de origen	Exportaciones de pacientes en laptops sin cifrar (T1)		\N	\N	Alto		Cifrar todas las laptops; prohibir exportaciones a Excel salvo autorización y con borrado posterior; habilitar DLP o bloqueo de descargas en MediCloud	TI	0–3 meses
31	2	L2	B6	L2, L3	T2, T3	\N	NC	Según informe de origen	Consentimiento premarcado y agrupado; marketing a toda la base (T2, T3)		\N	\N	Alto		Separar la aceptación del aviso del consentimiento para promociones con casilla desmarcada; registrar fecha y versión; suspender envíos a quien no haya dado consentimiento válido	Marketing + TI web + Oficial de datos	0–3 meses
32	2	M1	B7	M1	T2	\N	NC	Según informe de origen	Formulario de citas pide estado civil, ocupación e ingresos (T2)		\N	\N	Alto		Reducir el formulario a nombre, DNI, fecha de nacimiento y contacto; eliminar los datos excesivos ya recolectados	TI web + Oficial de datos	0–3 meses
33	2	G6	B8	G6		\N	NC	Según informe de origen	Incidente de marzo de 2026 no notificado; sin procedimiento		\N	\N	Alto		Aprobar procedimiento de gestión de incidentes con registro y notificación a la ANPD y a los titulares en el plazo del Reglamento (verificar); evaluar con asesoría legal el tratamiento del incidente de marzo	Oficial de datos + TI + Legal	0–3 meses
34	2	G2	B9	G2		\N	NC	Según informe de origen	Sin oficial de datos personales		\N	\N	Alto		Designar formalmente al oficial de datos personales con funciones, recursos y reporte a la gerencia	Gerencia general	0–3 meses
35	2	G4	B10	G4		\N	NC	Según informe de origen	Banco "Trabajadores" no inscrito; Postulantes y Videovigilancia sin dato		\N	\N	Alto		Inscribir "Trabajadores" y, tras confirmarlo, "Postulantes" y "Videovigilancia"; actualizar la inscripción de "Pacientes" (finalidades y flujo a EE. UU.)	Oficial de datos	0–3 meses
36	2	G7	B11	G7		\N	NC	Según informe de origen	Sin EIPD para tratamientos de alto riesgo		\N	\N	Alto		Elaborar EIPD de T1 (HC en la nube extranjera) y T6 (videovigilancia)	Oficial de datos + TI	0–3 meses
37	2	G8	B12	G8		\N	NC	Según informe de origen	Configuraciones por defecto contrarias a la privacidad		\N	\N	Alto		Incluir un checklist de privacidad por diseño y por defecto en la gestión de cambios y en la compra de software	TI + Oficial de datos	0–3 meses
38	2	D1	B13	D1, D2		\N	NC	Según informe de origen	Sin procedimiento ARCO (4 de 12 sin respuesta en 2025); sin baja en WhatsApp		\N	\N	Alto		Aprobar procedimiento ARCO con canal dedicado, registro y control de plazos del Reglamento; añadir baja en WhatsApp; responder las solicitudes pendientes	Oficial de datos + Atención al cliente + Marketing	0–3 meses
39	2	L4	B14	L4		\N	NC	Según informe de origen	Política de privacidad genérica de 2019; carteles solo en la entrada		\N	\N	Alto		Actualizar el aviso con el contenido del Art. 18 (destinatarios, flujo a EE. UU., plazos, derechos) y publicarlo en cada punto de recolección; carteles en todas las zonas videovigiladas; aviso para trabajadores y postulantes	Oficial de datos + Comunicaciones	0–3 meses
40	2	M3	B15	M3		\N	NC	Según informe de origen	Sin plazos de conservación; CV desde 2018		\N	\N	Alto		Aprobar política de conservación con plazos por banco (incluida la normativa sectorial de HC); depurar CV antiguos con acta de eliminación	Oficial de datos + RR. HH.	0–3 meses
41	2	S3	B16	S3		\N	NC	Según informe de origen	Confidencialidad incompleta con terceros y personal		\N	\N	Alto		Incluir cláusulas de confidencialidad de datos en contratos de trabajo y con todos los proveedores	RR. HH. + Legal	0–3 meses
42	2	S2	B17	S2, S4		\N	SE	Según informe de origen	Cifrado en tránsito, logs y medidas físicas sin evidencia		\N	\N	Alto		Documentar cifrado en tránsito, registros de acceso a la HC con revisión periódica y medidas físicas	TI	0–3 meses
43	2	R3	B18	R3		\N	NC	Según informe de origen	Sin registro de transferencias		\N	\N	Alto		Llevar un registro de transferencias y comunicaciones a terceros, empezando por MediCloud	Oficial de datos	0–3 meses
44	2	L3	B19	L3	T1, T4	\N	SE	Según informe de origen	No se sabe cómo se obtiene el consentimiento escrito para datos de salud		\N	\N	Alto		Confirmar la base de legitimación de la HC y de los descansos médicos; si se requiere consentimiento, recabarlo por escrito y conservar la prueba	Dirección médica + RR. HH. + Oficial de datos	0–3 meses
45	2	G3	B20	G3		\N	NC	Según informe de origen	Sin inventario de tratamientos		\N	\N	Medio		Formalizar el inventario de la sección 2 como registro de tratamientos y mantenerlo actualizado	Oficial de datos	3–6 meses
46	2	G1	B21	G1		\N	NC	Según informe de origen	Sin política interna aprobada		\N	\N	Medio		Aprobar y difundir una política interna de protección de datos firmada por la gerencia	Gerencia general + Oficial de datos	3–6 meses
47	2	G5	B22	G5		\N	NC	Según informe de origen	Capacitación limitada a la inducción		\N	\N	Medio		Plan anual de capacitación por rol (admisión, médicos, marketing, RR. HH.) con registro de asistencia	RR. HH. + Oficial de datos	3–6 meses
48	2	D4	B23	D4		\N	NC	Según informe de origen	Sin comunicación de rectificaciones a terceros		\N	\N	Medio		Incluirlo en el procedimiento ARCO y en los contratos con encargados	Oficial de datos	3–6 meses
49	2	M2	B24	M2		\N	NC	Según informe de origen	Sin procedimiento de actualización de datos		\N	\N	Medio		Verificar datos en cada atención y depurar periódicamente la base de marketing	Admisión + Marketing	3–6 meses
50	2	D3	B25	D3	T3, T5	\N	SE	Según informe de origen	Posible perfilado o filtrado automatizado (T3, T5)		\N	\N	Medio		Confirmar si existe; si existe, garantizar intervención humana e informarlo	Marketing + RR. HH.	3–6 meses
51	3	G2	B1	G2		\N	SE	Según informe de origen	Sin evidencia de un oficial de datos personales designado con funciones definidas		\N	\N	Alto		Designar formalmente al oficial de datos personales con funciones, recursos y reporte a la alta dirección	Rectorado + Secretaría General	0–3 meses
52	3	G4	B2	G4	T1, T2, T3, T4	\N	SE	Según informe de origen	Sin evidencia de inscripción de los bancos de estudiantes, docentes, egresados y postulantes en el Registro Nacional de Protección de Datos Personales (T1, T2, T3, T4)		\N	\N	Alto		Verificar las inscripciones vigentes e inscribir o actualizar cada banco con sus finalidades	Oficial de datos + Secretaría General	0–3 meses
53	3	G6	B3	G6		\N	P	Según informe de origen	Los incidentes informáticos se gestionan desde las áreas de TI, pero no consta un procedimiento que incluya la notificación a la Autoridad y a los titulares		\N	\N	Alto		Aprobar un procedimiento de incidentes con datos personales, con registro, criterios de gravedad y notificación en el plazo del Reglamento	Oficina de TI + Oficial de datos + Asesoría Jurídica	0–3 meses
54	3	L4	B4	L4	T1, T4, T5	\N	SE	Según informe de origen	Sin evidencia de aviso de privacidad con el contenido del Art. 18 en las plataformas y formularios de recolección (T1, T4, T5)		\N	\N	Alto		Redactar y publicar el aviso de privacidad en cada punto de recolección: finalidad, destinatarios, plazos, derechos y flujo transfronterizo	Oficial de datos + Comunicaciones	0–3 meses
55	3	D1	B5	D1		\N	SE	Según informe de origen	Las solicitudes académicas y administrativas se atienden, pero sin evidencia de un procedimiento ARCO con canal, registro y control de plazos		\N	\N	Alto		Aprobar un procedimiento ARCO con canal dedicado, registro de solicitudes y control de plazos	Oficial de datos + Secretaría General	0–3 meses
56	3	R1	B6	R1	T5	\N	SE	Según informe de origen	Sin evidencia de contratos con cláusulas de protección de datos para los proveedores que administran las plataformas académicas y de investigación (T5)		\N	\N	Alto		Inventariar a los proveedores con acceso a datos y firmar adendas de encargo con el contenido mínimo del Art. 30	Logística + Asesoría Jurídica + Oficial de datos	0–3 meses
57	3	S1	B7	S1	T1, T2, T5	\N	P	Según informe de origen	El acceso a los sistemas se controla con credenciales, pero sin evidencia de perfiles por rol ni de revisión periódica de accesos (T1, T2, T5)		\N	\N	Medio		Definir una matriz de accesos por perfil, aplicar mínimo privilegio y revisar los accesos cada trimestre	Oficina de TI	3–6 meses
58	3	S2	B8	S2, S4	T1, T5	\N	P	Según informe de origen	Se describen medidas de seguridad, pero sin evidencia de cifrado, registros de acceso ni respaldos con pruebas de restauración (T1, T5)		\N	\N	Medio		Documentar y verificar el cifrado en almacenamiento y tránsito, los logs de acceso a los datos y los respaldos con pruebas de restauración	Oficina de TI	3–6 meses
59	3	G1	B9	G1		\N	P	Según informe de origen	Se publican políticas de uso de tecnologías de información, pero sin evidencia de una política de protección de datos personales aprobada por la dirección		\N	\N	Medio		Aprobar y difundir una política de protección de datos personales alineada con la Ley 29733	Alta dirección + Oficial de datos	3–6 meses
60	3	G5	B10	G5		\N	P	Según informe de origen	La capacitación cubre el uso de recursos tecnológicos, pero sin evidencia de formación específica en protección de datos personales		\N	\N	Medio		Elaborar un plan anual de capacitación en protección de datos y registrar la asistencia	Recursos Humanos + Oficial de datos	3–6 meses
61	3	G3	B11	G3		\N	SE	Según informe de origen	Sin evidencia de un inventario o registro de tratamientos actualizado		\N	\N	Medio		Formalizar el inventario de la sección 2 como registro de tratamientos, con finalidad, datos, plazos y destinatarios	Oficial de datos	3–6 meses
62	3	G7	B12	G7	T5	\N	SE	Según informe de origen	Sin evidencia de evaluación de impacto para las plataformas de investigación con datos de personas (T5)		\N	\N	Medio		Elaborar evaluaciones de impacto de las plataformas académicas y de investigación que tratan datos a gran escala	Oficial de datos + Oficina de TI	3–6 meses
63	3	M3	B13	M3	T3, T4	\N	SE	Según informe de origen	Sin evidencia de plazos de conservación ni de eliminación segura para egresados y postulantes (T3, T4)		\N	\N	Medio		Aprobar una política de conservación con plazos por banco y depurar los datos vencidos con acta de eliminación	Oficial de datos + Archivo Central	3–6 meses
64	3	M1	B14	M1	T1, T4	\N	SE	Según informe de origen	Sin evidencia de revisión de los formularios de solicitud para recolectar solo los datos necesarios (T1, T4)		\N	\N	Medio		Revisar los formularios y retirar los campos excesivos	Oficial de datos + Secretaría Académica	3–6 meses
65	3	L2	B15	L2, L3	T3, T5	\N	SE	Según informe de origen	Sin evidencia de la base de legitimación ni del consentimiento registrado para tratamientos no académicos, como egresados e investigación (T3, T5)		\N	\N	Medio		Identificar la base de legitimación de cada tratamiento y recabar consentimientos con registro de fecha y versión donde corresponda	Oficial de datos + Asesoría Jurídica	3–6 meses
66	3	R2	B16	R2	T5	\N	SE	Según informe de origen	Sin evidencia de análisis de flujos transfronterizos en plataformas en la nube o en colaboraciones de investigación (T5)		\N	\N	Medio		Identificar los servicios que alojan datos fuera del Perú y documentar el nivel de protección o las garantías	Oficial de datos + Oficina de TI	3–6 meses
\.


--
-- Data for Name: seguimiento_plan; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.seguimiento_plan (id, plan_id, ts, fecha, contencion_ejecutada, evidencias, medicion, comentario, procesamiento, estado_anterior, estado_resultante, dictamen) FROM stdin;
\.


--
-- Data for Name: tratamiento; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.tratamiento (id, organizacion_id, nombre, finalidad, titulares, categorias_datos, datos_sensibles, base_legal, encargados, transferencia_internacional, conservacion, sistema, inscrito_rnpdp) FROM stdin;
1	1	Historias clínicas (MediCloud)	Atención médica de pacientes	Pacientes	Identificación, datos de salud	t	Prestación de servicios de salud	MediCloud (SaaS, proveedor peruano)	t	No definido	MediCloud (datos en EE. UU.)	si
2	1	Citas web	Agendar citas y enviar promociones	Pacientes y prospectos	Nombre, DNI, fecha de nacimiento, estado civil, ocupación, ingresos mensuales, correo, celular	t	Consentimiento (casilla premarcada)		f	No definido	Formulario web	desconocido
3	1	Marketing (WhatsApp y correo)	Promociones comerciales	Toda la base de pacientes	Nombre, celular, correo	f	Casilla premarcada del formulario		f	No definido	WhatsApp, correo	desconocido
4	1	Planilla	Gestión de remuneraciones	Trabajadores	Cuentas bancarias, sueldos, descansos médicos	t	Relación laboral	Proveedor local de nómina (solo cláusula de confidencialidad)	f	No definido	Proveedor de nómina	no
5	1	Selección de personal	Reclutamiento	Postulantes	CV	f	No definida	Google (Drive)	t	Sin plazo (CV desde 2018)	Correo y Google Drive compartido	desconocido
6	1	Videovigilancia	Seguridad de las sedes	Pacientes, visitantes y personal	Imágenes	f	Interés de seguridad		f	60 días	40 cámaras (incluye vestidor del laboratorio); carteles solo en la entrada principal	desconocido
7	2	Historias clínicas (MediCloud)	Atención médica de pacientes	Pacientes	Identificación, datos de salud	t	Prestación de servicios de salud	MediCloud (SaaS, proveedor peruano)	t	No definido	MediCloud (datos en EE. UU.)	si
8	2	Citas web	Agendar citas y enviar promociones	Pacientes y prospectos	Nombre, DNI, fecha de nacimiento, estado civil, ocupación, ingresos mensuales, correo, celular	t	Consentimiento (casilla premarcada)		f	No definido	Formulario web	desconocido
9	2	Marketing (WhatsApp y correo)	Promociones comerciales	Toda la base de pacientes	Nombre, celular, correo	f	Casilla premarcada del formulario		f	No definido	WhatsApp, correo	desconocido
10	2	Planilla	Gestión de remuneraciones	Trabajadores	Cuentas bancarias, sueldos, descansos médicos	t	Relación laboral	Proveedor local de nómina (solo cláusula de confidencialidad)	f	No definido	Proveedor de nómina	no
11	2	Selección de personal	Reclutamiento	Postulantes	CV	f	No definida	Google (Drive)	t	Sin plazo (CV desde 2018)	Correo y Google Drive compartido	desconocido
12	2	Videovigilancia	Seguridad de las sedes	Pacientes, visitantes y personal	Imágenes	f	Interés de seguridad		f	60 días	40 cámaras (incluye vestidor del laboratorio); carteles solo en la entrada principal	desconocido
\.


--
-- Data for Name: traza_agente; Type: TABLE DATA; Schema: public; Owner: pims
--

COPY public.traza_agente (id, evaluacion_id, ts, agente, tipo, nombre, entrada, salida) FROM stdin;
1	2	2026-11-05 18:28:58.876731+00	orquestador	fase	remediando		Agente planificador elaborando los planes de acción correctiva
2	2	2026-11-05 18:28:58.968163+00	planificador	inicio	mensaje	Elabora el plan de acciones correctivas del ciclo #2.	
3	2	2026-11-05 18:29:01.291459+00	planificador	modelo	tool_calls	{"herramientas": ["listar_brechas"]}	
4	2	2026-11-05 18:29:01.551507+00	planificador	herramienta	listar_brechas	{}	{"organizacion": {"id": 2, "nombre": "NovaSalud Clínicas S.A.C. (ficticia)", "sector": "Salud privada", "tamano": "3 sedes, 180 trabajadores, ~25 000 pacientes activos", "rol": "responsable", "alcance": "Toda la organización", "descripcion": "Clínica con consulta externa, laboratorio y odontología en Lima. No hay oficial de datos personales; el jefe de TI 've el tema'. Capacitación limitada a una charla de inducción. No se han realizado evaluaciones de impacto. Solicitudes ARCO llegan al correo de recepción sin procedimiento (2025: 12 recibidas, 4 sin respuesta). Laptops sin cifrar; en marzo de 2026 robaron una laptop con exportaciones Excel de pacientes y no se notificó a la Autoridad ni a los pacientes. Política de privacidad web: plantilla genérica de 2019 sin destinatarios, transferencias ni plazos de conservación."}, "indice_global": 12.1, "origen": "importado", "informe_origen": "Informe de evaluación de Priva – NovaSalud (P1-informe.md)", "fecha_inicio": "2026-11-05", "brechas": [{"codigo": "B13", "controles": "D1, D2", "control_nombre": "Procedimiento para atender solicitudes ARCO dentro de plazo", "tratamiento": "Organización", "datos_sensibles": false, "estado": "NC", "riesgo": "Alto", "agravante": "", "hallazgo": "Sin procedimiento ARCO (4 de 12 sin respuesta en 2025); sin baja en WhatsApp", "recomendacion": "Aprobar procedimiento ARCO con canal dedicado, registro y control de plazos del Reglamento; añadir baja en WhatsApp; responder las solicitudes pendientes", "responsable": "Oficial de datos + Atención al cliente + Marketing", "plazo": "0–3 meses", "iso": "A.7.3.1, A.7.3.6, A.7.3.8, A.7.3.9; A.7.3.4, A.7.3.5", "ley": "Art. 19–22, 24; Regl.; Art. 13, 22", "planes_existentes": []}, {"codigo": "B9", "controles": "G2", "control_nombre": "Responsable u oficial de datos personales designado, con funciones definidas", "tratamiento": "Organización", "datos_sensibles": false, "estado": "NC", "riesgo": "Alto", "agravante": "", "hallazgo": "Sin oficial de datos personales", "recomendacion": "Designar formalmente al oficial de datos personales con funciones, recursos y reporte a la gerencia", "responsable": "Gerencia general", "plazo": "0–3 meses", "iso": "6.3.1.1", "ley": "Regl. (oficial de datos personales)", "planes_existentes": []}, {"codigo": "B10", "controles": "G4", "control_nombre": "Bancos de datos inscritos en el Registro Nacional de Protección de Datos Personales", "tratamiento": "Organización", "datos_sensibles": false, "estado": "NC", "riesgo": "Alto", "agravante": "", "hallazgo": "Banco \\"Trabajadores\\" no inscrito; Postulantes y Videovigilancia sin dato", "recomendacion": "Inscribir \\"Trabajadores\\" y, tras confirmarlo, \\"Postulantes\\" y \\"Videovigilancia\\"; actualizar la inscripción de \\"Pacientes\\" (finalidades y flujo a EE. UU.)", "responsable": "Oficial de datos", "plazo": "0–3 meses", "iso": "— (requisito local)", "ley": "Art. 29, 34", "planes_existentes": []}, {"codigo": "B8", "controles": "G6", "control_nombre": "Gestión de incidentes con datos personales y notificación a la Autoridad y titulares", "tratamiento": "Organización", "datos_sensibles": false, "estado": "NC", "riesgo": "Alto", "agravante": "", "hallazgo": "Incidente de marzo de 2026 no notificado; sin procedimiento", "recomendacion": "Aprobar procedimiento de gestión de incidentes con registro y notificación a la ANPD y a los titulares en el plazo del Reglamento (verificar); evaluar con asesoría legal el tratamiento del incidente de marzo", "responsable": "Oficial de datos + TI + Legal", "plazo": "0–3 meses", "iso": "6.13.1.1, 6.13.1.5", "ley": "Art. 16; Regl. (notificación de incidentes)", "planes_existentes": []}, {"codigo": "B11", "controles": "G7", "control_nombre": "Evaluación de impacto en la privacidad para tratamientos de alto riesgo", "tratamiento": "Organización", "datos_sensibles": false, "estado": "NC", "riesgo": "Alto", "agravante": "", "hallazgo": "Sin EIPD para tratamientos de alto riesgo", "recomendacion": "Elaborar EIPD de T1…
5	2	2026-11-05 18:35:16.062715+00	orquestador	fase	error		Cuota del plan gratuito agotada (429). Espere unos minutos o hasta el día siguiente. Detalle: Error code: 429
6	3	2026-11-05 20:36:04.901938+00	orquestador	fase	remediando		Agente planificador elaborando los planes de acción correctiva
7	3	2026-11-05 20:36:05.010896+00	planificador	inicio	mensaje	Elabora el plan de acciones correctivas del ciclo #3.	
8	3	2026-11-05 20:36:11.917157+00	planificador	modelo	tool_calls	{"herramientas": ["listar_brechas"]}	
9	3	2026-11-05 20:36:11.974267+00	planificador	herramienta	listar_brechas	{}	{"organizacion": {"id": 3, "nombre": "Unsa", "sector": "Educación Superior Universitaria", "tamano": "Grande", "rol": "responsable", "alcance": "Regional y Nacional", "descripcion": "- Gestión y almacenamiento de datos personales de estudiantes, docentes, egresados y personal administrativo.\\r\\n- Control de acceso a sistemas institucionales mediante credenciales de usuario.\\r\\n- Publicación de políticas y normativas institucionales relacionadas con el uso de tecnologías de información.\\r\\n- Atención de solicitudes académicas y administrativas que involucran tratamiento de datos personales.\\r\\n- Implementación de medidas de seguridad para proteger la información institucional.\\r\\n- Gestión de incidentes informáticos a través de las áreas responsables de tecnologías de información.\\r\\n- Capacitación y orientación sobre el uso adecuado de recursos tecnológicos institucionales.\\r\\n- Administración de plataformas académicas, administrativas y de investigación."}, "indice_global": null, "origen": "importado", "informe_origen": "Gestión Académica de Estudiantes", "fecha_inicio": "2026-11-05", "brechas": [{"codigo": "B5", "controles": "D1", "control_nombre": "Procedimiento para atender solicitudes ARCO dentro de plazo", "tratamiento": "Organización", "datos_sensibles": false, "estado": "SE", "riesgo": "Alto", "agravante": "", "hallazgo": "Las solicitudes académicas y administrativas se atienden, pero sin evidencia de un procedimiento ARCO con canal, registro y control de plazos", "recomendacion": "Aprobar un procedimiento ARCO con canal dedicado, registro de solicitudes y control de plazos", "responsable": "Oficial de datos + Secretaría General", "plazo": "0–3 meses", "iso": "A.7.3.1, A.7.3.6, A.7.3.8, A.7.3.9", "ley": "Art. 19–22, 24; Regl.", "planes_existentes": []}, {"codigo": "B1", "controles": "G2", "control_nombre": "Responsable u oficial de datos personales designado, con funciones definidas", "tratamiento": "Organización", "datos_sensibles": false, "estado": "SE", "riesgo": "Alto", "agravante": "", "hallazgo": "Sin evidencia de un oficial de datos personales designado con funciones definidas", "recomendacion": "Designar formalmente al oficial de datos personales con funciones, recursos y reporte a la alta dirección", "responsable": "Rectorado + Secretaría General", "plazo": "0–3 meses", "iso": "6.3.1.1", "ley": "Regl. (oficial de datos personales)", "planes_existentes": []}, {"codigo": "B2", "controles": "G4", "control_nombre": "Bancos de datos inscritos en el Registro Nacional de Protección de Datos Personales", "tratamiento": "T1, T2, T3, T4", "datos_sensibles": false, "estado": "SE", "riesgo": "Alto", "agravante": "", "hallazgo": "Sin evidencia de inscripción de los bancos de estudiantes, docentes, egresados y postulantes en el Registro Nacional de Protección de Datos Personales (T1, T2, T3, T4)", "recomendacion": "Verificar las inscripciones vigentes e inscribir o actualizar cada banco con sus finalidades", "responsable": "Oficial de datos + Secretaría General", "plazo": "0–3 meses", "iso": "— (requisito local)", "ley": "Art. 29, 34", "planes_existentes": []}, {"codigo": "B3", "controles": "G6", "control_nombre": "Gestión de incidentes con datos personales y notificación a la Autoridad y titulares", "tratamiento": "Organización", "datos_sensibles": false, "estado": "P", "riesgo": "Alto", "agravante": "", "hallazgo": "Los incidentes informáticos se gestionan desde las áreas de TI, pero no consta un procedimiento que incluya la notificación a la Autoridad y a los titulares", "recomendacion": "Aprobar un procedimiento de incidentes con datos personales, con registro, criterios de gravedad y notificación en el plazo del Reglamento", "responsable": "Oficina de TI + Oficial de datos + Asesoría Jurídica", "plazo": "0–3 meses", "iso": "6.13.1.1, 6.13.1.5", "ley": "Art. 16; Regl. (notificación de incidentes)", "planes_existentes": []}, {"codigo": "B4", "controles": "L4", "control_nombre": "Información al titular (aviso de privacida…
10	3	2026-11-05 20:36:50.266266+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
11	3	2026-11-05 20:36:50.305531+00	planificador	herramienta	crear_plan	{"titulo": "Verificación de la designación formal del Oficial de Datos Personales (G2)", "indicador": "Porcentaje de formalización de la designación del Oficial de Datos Personales", "verificacion_dias": 30, "metodo": "Revisión documental de actos administrativos emitidos por el Rectorado", "meta": "100% formalizado con resolución institucional y funciones asignadas", "tipo": "verificacion", "acciones": [{"responsable": "Secretaría General", "descripcion": "Solicitar al Rectorado y Secretaría General la resolución o acta formal de designación del Oficial de Datos Personales y sus funciones.", "plazo_dias": 30, "evidencia_cierre": "Copia de la Resolución Rectoral de designación del Oficial de Datos Personales."}, {"descripcion": "Verificar el alcance del nombramiento, líneas de reporte a la alta dirección y asignación de funciones del Oficial de Datos.", "responsable": "Oficial de datos", "plazo_dias": 45, "evidencia_cierre": "Informe de validación de funciones del Oficial de Datos Personales."}], "brechas": ["B1"]}	{"ok": true, "codigo": "AC-01", "riesgo": "Alto", "pendientes": {"sin_plan": ["B3", "B7", "B8", "B9", "B10"], "se_sin_verificacion": ["B2", "B4", "B5", "B6", "B11", "B12", "B13", "B14", "B15", "B16"]}}
12	3	2026-11-05 20:36:56.534315+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
13	3	2026-11-05 20:36:56.56216+00	planificador	herramienta	crear_plan	{"acciones": [{"responsable": "Oficina de TI", "plazo_dias": 45, "descripcion": "Elaborar el procedimiento formal de gestión de incidentes de seguridad con datos personales que incluya niveles de gravedad y plazos de notificación a la ANPD.", "evidencia_cierre": "Documento del procedimiento de gestión de incidentes de datos personales redactado."}, {"responsable": "Asesoría Jurídica", "evidencia_cierre": "Resolución de aprobación y protocolo difundido a los equipos correspondientes.", "descripcion": "Obtener la aprobación formal del procedimiento e implementarlo operativamente.", "plazo_dias": 75}], "verificacion_dias": 60, "meta": "100% de incidentes categorizados y reportados en el plazo reglamentario", "brechas": ["B3"], "contencion": "Emitir una directiva provisional de reporte inmediato de incidentes de seguridad de datos personales a Asesoría Jurídica dentro de las 24 horas de detectados.", "contencion_dias": 7, "indicador": "Cumplimiento del protocolo de notificación de incidentes de datos personales", "tipo": "correctiva", "metodo": "Simulacro de brecha de datos y verificación del flujo de notificación y registros", "causa": "Inexistencia de un procedimiento institucional que articule la respuesta técnica de TI con las obligaciones legales de notificación de incidentes a la ANPD y a los titulares de datos según la Ley 29733.", "titulo": "Implementación del procedimiento de gestión de incidentes con datos personales (G6)", "causa_categoria": "Procedimiento", "porques": ["¿Por qué los incidentes no contemplan la notificación a la ANPD ni a los titulares? Porque el protocolo actual solo aborda la continuidad técnica de TI.", "¿Por qué el protocolo solo aborda la continuidad técnica? Porque no se incluyó la perspectiva legal y reglamentaria de datos personales en el diseño del procedimiento.", "¿Por qué faltó la perspectiva legal y reglamentaria? Porque no se articularon los requisitos del Reglamento de la Ley 29733 entre TI y Asesoría Jurídica."]}	{"ok": true, "codigo": "AC-02", "riesgo": "Alto", "pendientes": {"sin_plan": ["B7", "B8", "B9", "B10"], "se_sin_verificacion": ["B2", "B4", "B5", "B6", "B11", "B12", "B13", "B14", "B15", "B16"]}}
14	3	2026-11-05 20:42:22.921596+00	orquestador	fase	error		Cuota del plan gratuito agotada (429). Espere unos minutos o hasta el día siguiente. Detalle: Error code: 429
15	3	2026-11-12 20:02:11.41278+00	orquestador	fase	remediando		Agente planificador elaborando los planes de acción correctiva
16	3	2026-11-12 20:02:11.810551+00	planificador	inicio	mensaje	Elabora el plan de acciones correctivas del ciclo #3. Se reanuda una ejecución interrumpida: ya existen 2 planes.	
17	3	2026-11-12 20:09:44.215119+00	planificador	modelo	tool_calls	{"herramientas": ["listar_brechas"]}	
19	3	2026-11-12 20:10:51.342238+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
20	3	2026-11-12 20:10:51.397921+00	planificador	herramienta	crear_plan	{"indicador": "Porcentaje de evidencias de atención ARCO recopiladas y evaluadas", "titulo": "Verificación del procedimiento de atención de derechos ARCO", "meta": "100% de canales y solicitudes identificados y reevaluados", "brechas": ["B5"], "tipo": "verificacion", "acciones": [{"descripcion": "Recopilar evidencia documental o registros existentes sobre la recepción y atención de solicitudes de derechos ARCO en la universidad", "responsable": "Secretaría General", "plazo_dias": 30, "evidencia_cierre": "Informe de recopilación de solicitudes ARCO atendidas y canales actuales"}, {"responsable": "Oficial de datos", "plazo_dias": 45, "descripcion": "Reevaluar el control D1 para determinar si cumple con los requisitos normativos del Reglamento de la Ley 29733", "evidencia_cierre": "Ficha de reevaluación del control D1"}], "verificacion_dias": 60}	{"ok": true, "codigo": "AC-03", "riesgo": "Alto", "pendientes": {"sin_plan": ["B7", "B8", "B9", "B10"], "se_sin_verificacion": ["B2", "B4", "B6", "B11", "B12", "B13", "B14", "B15", "B16"]}}
21	3	2026-11-12 20:10:57.29334+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
22	3	2026-11-12 20:10:57.309887+00	planificador	herramienta	crear_plan	{"brechas": ["B2"], "tipo": "verificacion", "acciones": [{"plazo_dias": 30, "evidencia_cierre": "Informe de búsqueda de registros o constancias emitidas por la ANPD", "responsable": "Secretaría General", "descripcion": "Recopilar constancias de inscripción o solicitudes de trámite ante la ANPD para los bancos de datos de estudiantes, docentes, egresados y postulantes (T1, T2, T3, T4)"}, {"evidencia_cierre": "Ficha de reevaluación del control G4", "responsable": "Oficial de datos", "descripcion": "Reevaluar el control G4 verificando la cobertura y actualización del registro de bancos de datos institucionales", "plazo_dias": 45}], "indicador": "Porcentaje de bancos de datos con estado de inscripción verificado", "meta": "100% de bancos de datos (T1, T2, T3, T4) reevaluados", "titulo": "Verificación de inscripción de bancos de datos en el RNPDP", "verificacion_dias": 60}	{"ok": true, "codigo": "AC-04", "riesgo": "Alto", "pendientes": {"sin_plan": ["B7", "B8", "B9", "B10"], "se_sin_verificacion": ["B4", "B6", "B11", "B12", "B13", "B14", "B15", "B16"]}}
27	3	2026-11-12 20:11:27.665662+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
28	3	2026-11-12 20:11:27.687181+00	planificador	herramienta	crear_plan	{"titulo": "Elaboración y aprobación de la Política de Protección de Datos Personales", "verificacion_dias": 90, "causa_categoria": "Documentación", "brechas": ["B9"], "porques": ["¿Por qué no se dispone de una política de protección de datos personales aprobada? Porque solo existen normativas sobre uso de tecnologías de información.", "¿Por qué solo hay políticas de TI? Porque no se redactó un documento específico de protección de datos para la gestión institucional.", "¿Por qué no se redactó? Porque no se definieron formalmente los requerimientos de gobernanza PIMS en la dirección.", "¿Por qué no se definieron los requerimientos PIMS? Porque la alta dirección no había establecido la obligatoriedad de la política institucional de privacidad."], "causa": "La organización no cuenta con una política de protección de datos personales formalizada porque las normativas existentes se limitan al uso general de TI sin considerar los requisitos legales y normativos específicos de privacidad.", "meta": "100% de la política aprobada y publicada oficialmente", "contencion": "No requiere: La ausencia de política formal no genera exposición inmediata de datos, pero requiere formalización para guiar las operaciones.", "acciones": [{"responsable": "Oficial de datos", "descripcion": "Elaborar la propuesta de Política de Protección de Datos Personales de la universidad alineada con la Ley 29733 y la norma ISO/IEC 27701", "evidencia_cierre": "Documento del proyecto de Política de PDP formalizado", "plazo_dias": 60}, {"evidencia_cierre": "Resolución directiva de aprobación y enlace web de publicación", "plazo_dias": 90, "responsable": "Alta dirección", "descripcion": "Aprobar mediante resolución de la alta dirección la Política de PDP y difundirla a través del portal web institucional"}], "tipo": "correctiva", "indicador": "Porcentaje de publicación e implementación de la Política de Protección de Datos Personales"}	{"ok": true, "codigo": "AC-07", "riesgo": "Medio", "pendientes": {"sin_plan": ["B7", "B8", "B10"], "se_sin_verificacion": ["B11", "B12", "B13", "B14", "B15", "B16"]}}
31	3	2026-11-12 20:13:24.955262+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
32	3	2026-11-12 20:13:24.978501+00	planificador	herramienta	crear_plan	{"titulo": "Implementación de controles de seguridad técnica (accesos, cifrado, logs y respaldos)", "indicador": "Porcentaje de controles de seguridad técnica (perfiles, cifrado, logs y respaldos) implementados y auditados", "acciones": [{"evidencia_cierre": "Matriz de accesos aprobada y acta del primer control trimestral de usuarios", "responsable": "Oficina de TI", "descripcion": "Establecer la matriz de accesos por roles (mínimo privilegio) y el procedimiento de revisión trimestral para los sistemas T1, T2 y T5", "plazo_dias": 90}, {"descripcion": "Configurar y verificar el cifrado en almacenamiento/tránsito, la retención de logs de acceso a datos y las pruebas de restauración de copias de respaldo", "evidencia_cierre": "Informe técnico con evidencias de cifrado, logs de auditoría y acta de prueba de restauración", "plazo_dias": 120, "responsable": "Oficina de TI"}], "causa_categoria": "Tecnología", "causa": "Falta de procedimientos técnicos formalizados para la gestión de accesos, cifrado y trazabilidad de datos personales en la infraestructura de TI.", "contencion": "No requiere: Los sistemas cuentan con controles de acceso por credenciales y medidas básicas de TI; se requiere formalizar e implementar los controles avanzados sin interrumpir la operación.", "verificacion_dias": 90, "tipo": "correctiva", "brechas": ["B7", "B8"], "porques": ["¿Por qué no hay matriz de perfiles ni evidencia de cifrado y logs de PDP? Porque las operaciones de TI aplican controles estándar sin especificación de privacidad.", "¿Por qué no hay especificación de privacidad en TI? Porque no existía una norma técnica interna de seguridad de datos personales.", "¿Por qué no existía una norma técnica interna? Porque no se habían trasladado los requisitos del Art. 16 de la Ley 29733 al estándar de TI.", "¿Por qué no se trasladaron los requisitos? Porque faltaba articulación entre la gestión de TI y la gobernanza de protección de datos."], "meta": "100% de medidas técnicas de seguridad verificadas e implementadas en T1, T2 y T5"}	{"ok": true, "codigo": "AC-09", "riesgo": "Medio", "pendientes": {"sin_plan": [], "se_sin_verificacion": ["B11", "B12", "B13", "B14", "B15", "B16"]}}
33	3	2026-11-12 20:13:32.326977+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
34	3	2026-11-12 20:13:32.346272+00	planificador	herramienta	crear_plan	{"verificacion_dias": 90, "meta": "100% de los tratamientos institucionales registrados e inventariados", "brechas": ["B11"], "indicador": "Porcentaje de tratamientos de datos verificados en el inventario institucional", "titulo": "Verificación del registro e inventario de tratamientos de datos personales", "tipo": "verificacion", "acciones": [{"descripcion": "Recopilar los inventarios o listados de tratamiento de datos existentes en las distintas áreas de la universidad", "plazo_dias": 45, "responsable": "Oficial de datos", "evidencia_cierre": "Documento compilado de inventarios de datos personales recopilados"}, {"plazo_dias": 60, "responsable": "Oficial de datos", "descripcion": "Reevaluar el control G3 contrastando la información recopilada con el estándar de registro de tratamientos PIMS", "evidencia_cierre": "Ficha de reevaluación del control G3"}]}	{"ok": true, "codigo": "AC-10", "riesgo": "Medio", "pendientes": {"sin_plan": [], "se_sin_verificacion": ["B12", "B13", "B14", "B15", "B16"]}}
35	3	2026-11-12 20:13:40.789819+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
18	3	2026-11-12 20:09:44.24457+00	planificador	herramienta	listar_brechas	{}	{"organizacion": {"id": 3, "nombre": "Unsa", "sector": "Educación Superior Universitaria", "tamano": "Grande", "rol": "responsable", "alcance": "Regional y Nacional", "descripcion": "- Gestión y almacenamiento de datos personales de estudiantes, docentes, egresados y personal administrativo.\\r\\n- Control de acceso a sistemas institucionales mediante credenciales de usuario.\\r\\n- Publicación de políticas y normativas institucionales relacionadas con el uso de tecnologías de información.\\r\\n- Atención de solicitudes académicas y administrativas que involucran tratamiento de datos personales.\\r\\n- Implementación de medidas de seguridad para proteger la información institucional.\\r\\n- Gestión de incidentes informáticos a través de las áreas responsables de tecnologías de información.\\r\\n- Capacitación y orientación sobre el uso adecuado de recursos tecnológicos institucionales.\\r\\n- Administración de plataformas académicas, administrativas y de investigación."}, "indice_global": null, "origen": "importado", "informe_origen": "Gestión Académica de Estudiantes", "fecha_inicio": "2026-11-05", "brechas": [{"codigo": "B5", "controles": "D1", "control_nombre": "Procedimiento para atender solicitudes ARCO dentro de plazo", "tratamiento": "Organización", "datos_sensibles": false, "estado": "SE", "riesgo": "Alto", "agravante": "", "hallazgo": "Las solicitudes académicas y administrativas se atienden, pero sin evidencia de un procedimiento ARCO con canal, registro y control de plazos", "recomendacion": "Aprobar un procedimiento ARCO con canal dedicado, registro de solicitudes y control de plazos", "responsable": "Oficial de datos + Secretaría General", "plazo": "0–3 meses", "iso": "A.7.3.1, A.7.3.6, A.7.3.8, A.7.3.9", "ley": "Art. 19–22, 24; Regl.", "planes_existentes": []}, {"codigo": "B1", "controles": "G2", "control_nombre": "Responsable u oficial de datos personales designado, con funciones definidas", "tratamiento": "Organización", "datos_sensibles": false, "estado": "SE", "riesgo": "Alto", "agravante": "", "hallazgo": "Sin evidencia de un oficial de datos personales designado con funciones definidas", "recomendacion": "Designar formalmente al oficial de datos personales con funciones, recursos y reporte a la alta dirección", "responsable": "Rectorado + Secretaría General", "plazo": "0–3 meses", "iso": "6.3.1.1", "ley": "Regl. (oficial de datos personales)", "planes_existentes": ["AC-01"]}, {"codigo": "B2", "controles": "G4", "control_nombre": "Bancos de datos inscritos en el Registro Nacional de Protección de Datos Personales", "tratamiento": "T1, T2, T3, T4", "datos_sensibles": false, "estado": "SE", "riesgo": "Alto", "agravante": "", "hallazgo": "Sin evidencia de inscripción de los bancos de estudiantes, docentes, egresados y postulantes en el Registro Nacional de Protección de Datos Personales (T1, T2, T3, T4)", "recomendacion": "Verificar las inscripciones vigentes e inscribir o actualizar cada banco con sus finalidades", "responsable": "Oficial de datos + Secretaría General", "plazo": "0–3 meses", "iso": "— (requisito local)", "ley": "Art. 29, 34", "planes_existentes": []}, {"codigo": "B3", "controles": "G6", "control_nombre": "Gestión de incidentes con datos personales y notificación a la Autoridad y titulares", "tratamiento": "Organización", "datos_sensibles": false, "estado": "P", "riesgo": "Alto", "agravante": "", "hallazgo": "Los incidentes informáticos se gestionan desde las áreas de TI, pero no consta un procedimiento que incluya la notificación a la Autoridad y a los titulares", "recomendacion": "Aprobar un procedimiento de incidentes con datos personales, con registro, criterios de gravedad y notificación en el plazo del Reglamento", "responsable": "Oficina de TI + Oficial de datos + Asesoría Jurídica", "plazo": "0–3 meses", "iso": "6.13.1.1, 6.13.1.5", "ley": "Art. 16; Regl. (notificación de incidentes)", "planes_existentes": ["AC-02"]}, {"codigo": "B4", "controles": "L4", "control_nombre": "Información al titular (avis…
23	3	2026-11-12 20:11:06.143511+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
24	3	2026-11-12 20:11:06.161737+00	planificador	herramienta	crear_plan	{"meta": "100% de puntos de recolección (T1, T4, T5) verificados", "tipo": "verificacion", "brechas": ["B4"], "acciones": [{"plazo_dias": 30, "descripcion": "Recopilar evidencia documental o capturas de pantalla de los avisos de privacidad vigentes en plataformas y formularios de recolección (T1, T4, T5)", "evidencia_cierre": "Documento de compilación de avisos de privacidad recopilados", "responsable": "Oficina de TI"}, {"plazo_dias": 45, "responsable": "Oficial de datos", "evidencia_cierre": "Ficha de reevaluación del control L4", "descripcion": "Reevaluar el control L4 comparando los avisos existentes con los requisitos del Art. 18 de la Ley 29733"}], "indicador": "Porcentaje de puntos de recolección evaluados sobre cumplimiento del contenido mínimo legal", "titulo": "Verificación de avisos de privacidad en plataformas de recolección", "verificacion_dias": 60}	{"ok": true, "codigo": "AC-05", "riesgo": "Alto", "pendientes": {"sin_plan": ["B7", "B8", "B9", "B10"], "se_sin_verificacion": ["B6", "B11", "B12", "B13", "B14", "B15", "B16"]}}
25	3	2026-11-12 20:11:12.211665+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
26	3	2026-11-12 20:11:12.226572+00	planificador	herramienta	crear_plan	{"brechas": ["B6"], "meta": "100% de contratos T5 evaluados conforme al Art. 30 de la Ley 29733", "titulo": "Verificación de cláusulas de protección de datos en contratos de encargados", "indicador": "Porcentaje de contratos de proveedores de plataformas T5 verificados", "acciones": [{"responsable": "Logística", "descripcion": "Recopilar los contratos y acuerdos de nivel de servicio (SLA) vigentes con proveedores de plataformas académicas y de investigación (T5)", "plazo_dias": 30, "evidencia_cierre": "Expediente de contratos recopilados de proveedores de T5"}, {"plazo_dias": 45, "evidencia_cierre": "Ficha de reevaluación del control R1", "responsable": "Asesoría Jurídica", "descripcion": "Reevaluar el control R1 verificando la presencia de cláusulas del Art. 30 de la Ley 29733 en los contratos recopilados"}], "tipo": "verificacion", "verificacion_dias": 60}	{"ok": true, "codigo": "AC-06", "riesgo": "Alto", "pendientes": {"sin_plan": ["B7", "B8", "B9", "B10"], "se_sin_verificacion": ["B11", "B12", "B13", "B14", "B15", "B16"]}}
29	3	2026-11-12 20:11:32.401646+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
30	3	2026-11-12 20:11:32.418699+00	planificador	herramienta	crear_plan	{"titulo": "Plan anual de capacitación y concientización en protección de datos personales", "porques": ["¿Por qué no hay capacitación en protección de datos? Porque los programas actuales solo abordan el uso de recursos tecnológicos.", "¿Por qué solo abordan el uso de recursos tecnológicos? Porque no se diseñaron módulos específicos sobre normativa de datos personales.", "¿Por qué no se diseñaron los módulos? Porque Recursos Humanos no contaba con el plan de competencias normativas ni el apoyo técnico del Oficial de datos.", "¿Por qué no se solicitó la capacitación? Porque no se habían identificado formalmente los riesgos de privacidad derivados del factor humano."], "brechas": ["B10"], "meta": "Al menos 80% del personal administrativo y docente capacitado", "acciones": [{"plazo_dias": 60, "evidencia_cierre": "Documento del Plan Anual de Capacitación aprobado con sílabo y fechas", "responsable": "Recursos Humanos", "descripcion": "Diseñar el plan anual de capacitación en protección de datos personales con contenidos adaptados a los roles administrativos y docentes"}, {"evidencia_cierre": "Registros de asistencia firmados y material de capacitación archivado", "plazo_dias": 120, "responsable": "Oficial de datos", "descripcion": "Ejecutar la primera jornada de capacitación obligatoria y registrar la asistencia e instructivos entregados al personal"}], "indicador": "Porcentaje de personal con rol clave capacitado en protección de datos personales", "tipo": "correctiva", "verificacion_dias": 90, "contencion": "No requiere: Las actividades de concientización son continuas y no generan una exposición de datos en un instante específico.", "causa": "Las actividades de capacitación institucionales se enfocan exclusivamente en el uso operativo de TI sin incluir formación en protección de datos personales ni en deberes de confidencialidad.", "causa_categoria": "Personas"}	{"ok": true, "codigo": "AC-08", "riesgo": "Medio", "pendientes": {"sin_plan": ["B7", "B8"], "se_sin_verificacion": ["B11", "B12", "B13", "B14", "B15", "B16"]}}
41	3	2026-11-12 20:14:01.246214+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
42	3	2026-11-12 20:14:01.269251+00	planificador	herramienta	crear_plan	{"acciones": [{"descripcion": "Recopilar la fundamentación legal y formatos de consentimiento utilizados en actividades con egresados e investigación (T3, T5)", "plazo_dias": 45, "evidencia_cierre": "Informe sobre la base legal y mecanismos de consentimiento vigentes", "responsable": "Asesoría Jurídica"}, {"descripcion": "Reevaluar los controles L2 y L3 constatando el cumplimiento de las condiciones del consentimiento según los Art. 5, 13 y 14 de la Ley 29733", "evidencia_cierre": "Ficha de reevaluación de los controles L2 y L3", "plazo_dias": 60, "responsable": "Oficial de datos"}], "indicador": "Porcentaje de tratamientos no académicos con legitimación y consentimiento verificados", "verificacion_dias": 90, "titulo": "Verificación de legitimación legal y consentimiento en tratamientos no académicos", "tipo": "verificacion", "brechas": ["B15"], "meta": "100% de tratamientos T3 y T5 evaluados"}	{"ok": true, "codigo": "AC-14", "riesgo": "Medio", "pendientes": {"sin_plan": [], "se_sin_verificacion": ["B16"]}}
45	3	2026-11-12 20:14:49.047381+00	planificador	modelo	tool_calls	{"herramientas": ["ver_cobertura"]}	
49	3	2026-11-12 20:16:41.840774+00	planificador	modelo	stop	{"herramientas": []}	Se ha completado exitosamente la elaboración y registro del plan de acciones correctivas para el ciclo #3. Se han planificado y vinculado la totalidad de las 16 brechas identificadas en el informe de evaluación PIMS (planes AC-01 a AC-15), abordando tanto las acciones correctivas de causas raíz como los planes de verificación para brechas sin evidencia, con la designación del Oficial de Datos Personales (AC-01) identificada como la dependencia crítica principal para la ejecución de la gobernanza.
36	3	2026-11-12 20:13:40.806165+00	planificador	herramienta	crear_plan	{"titulo": "Verificación de evaluaciones de impacto en la privacidad para tratamientos de investigación", "meta": "100% del sistema T5 reevaluado respecto a la necesidad de PIA", "acciones": [{"plazo_dias": 45, "responsable": "Oficina de TI", "evidencia_cierre": "Informe de antecedentes de evaluación de riesgos en T5", "descripcion": "Recopilar estudios de riesgo, análisis de seguridad o evaluaciones previas efectuadas a la plataforma de investigación T5"}, {"evidencia_cierre": "Ficha de reevaluación del control G7", "descripcion": "Reevaluar el control G7 determinando si la plataforma T5 requiere una Evaluación de Impacto en la Privacidad (EIP/PIA) formal", "responsable": "Oficial de datos", "plazo_dias": 60}], "brechas": ["B12"], "verificacion_dias": 90, "indicador": "Porcentaje de sistemas de investigación evaluados en cuanto a impacto en la privacidad", "tipo": "verificacion"}	{"ok": true, "codigo": "AC-11", "riesgo": "Medio", "pendientes": {"sin_plan": [], "se_sin_verificacion": ["B13", "B14", "B15", "B16"]}}
37	3	2026-11-12 20:13:48.098461+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
38	3	2026-11-12 20:13:48.113915+00	planificador	herramienta	crear_plan	{"verificacion_dias": 90, "brechas": ["B13"], "tipo": "verificacion", "meta": "100% de los tratamientos T3 y T4 reevaluados", "indicador": "Porcentaje de procesos de conservación y eliminación de datos reevaluados", "acciones": [{"descripcion": "Recopilar la tabla de retención documental y actas de baja o eliminación de archivos aplicadas a egresados y postulantes (T3, T4)", "plazo_dias": 45, "evidencia_cierre": "Compilado de reglas de retención y actas de eliminación existentes", "responsable": "Archivo Central"}, {"responsable": "Oficial de datos", "plazo_dias": 60, "descripcion": "Reevaluar el control M3 evaluando el cumplimiento de la política de conservación y eliminación segura según el Art. 8 de la Ley 29733", "evidencia_cierre": "Ficha de reevaluación del control M3"}], "titulo": "Verificación de plazos de conservación y eliminación de datos personales"}	{"ok": true, "codigo": "AC-12", "riesgo": "Medio", "pendientes": {"sin_plan": [], "se_sin_verificacion": ["B14", "B15", "B16"]}}
39	3	2026-11-12 20:13:53.736379+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
40	3	2026-11-12 20:13:53.752389+00	planificador	herramienta	crear_plan	{"tipo": "verificacion", "titulo": "Verificación del principio de minimización en formularios de recolección", "verificacion_dias": 90, "acciones": [{"descripcion": "Recopilar copias físicas y digitales de los formularios de solicitud de trámites de estudiantes y postulantes (T1, T4)", "responsable": "Secretaría Académica", "plazo_dias": 45, "evidencia_cierre": "Expediente muestral de formularios de recolección de datos"}, {"descripcion": "Reevaluar el control M1 determinando si los campos solicitados cumplen con el principio de minimización del Art. 7 de la Ley 29733", "responsable": "Oficial de datos", "plazo_dias": 60, "evidencia_cierre": "Ficha de reevaluación del control M1"}], "brechas": ["B14"], "meta": "100% de los formularios de T1 y T4 reevaluados", "indicador": "Porcentaje de formularios institucionales reevaluados sobre minimización de datos"}	{"ok": true, "codigo": "AC-13", "riesgo": "Medio", "pendientes": {"sin_plan": [], "se_sin_verificacion": ["B15", "B16"]}}
43	3	2026-11-12 20:14:09.458197+00	planificador	modelo	tool_calls	{"herramientas": ["crear_plan"]}	
44	3	2026-11-12 20:14:09.47681+00	planificador	herramienta	crear_plan	{"meta": "100% de los flujos transfronterizos en T5 reevaluados", "acciones": [{"responsable": "Oficina de TI", "descripcion": "Recopilar la información sobre la ubicación física de servidores en la nube y acuerdos internacionales aplicables a la plataforma T5", "evidencia_cierre": "Informe técnico de flujos internacionales de datos en T5", "plazo_dias": 45}, {"evidencia_cierre": "Ficha de reevaluación del control R2", "plazo_dias": 60, "descripcion": "Reevaluar el control R2 verificando si las transferencias cumplen con los requisitos de nivel adecuado o autorización según los Art. 11 y 15 de la Ley 29733", "responsable": "Oficial de datos"}], "brechas": ["B16"], "verificacion_dias": 90, "titulo": "Verificación de flujos transfronterizos de datos personales", "indicador": "Porcentaje de transferencias internacionales de datos verificadas", "tipo": "verificacion"}	{"ok": true, "codigo": "AC-15", "riesgo": "Medio", "pendientes": {"sin_plan": [], "se_sin_verificacion": []}}
46	3	2026-11-12 20:14:49.058921+00	planificador	herramienta	ver_cobertura	{}	{"ok": true, "brechas_sin_plan": [], "se_sin_verificacion": []}
47	3	2026-11-12 20:14:56.657484+00	planificador	modelo	tool_calls	{"herramientas": ["finalizar_plan"]}	
48	3	2026-11-12 20:14:56.674711+00	planificador	herramienta	finalizar_plan	{"resumen": "El plan de acciones correctivas del ciclo #3 cubre la totalidad de las 16 brechas identificadas en la evaluación PIMS de la Universidad Nacional de San Agustín (UNSA). Las causas raíz más frecuentes corresponden a la falta de gobernanza y formalización documental específica en protección de datos (categorías Documentación, Tecnología y Personas), priorizándose la contención y remediación de controles críticos. La dependencia crítica transversal del plan radica en la designación formal del Oficial de Datos Personales (AC-01), rol del cual dependen la articulación institucional, la aprobación de la Política de PDP (AC-07), la implementación del procedimiento de incidentes (AC-02) y la formalización de las verificaciones de los derechos ARCO y registro de bancos de datos."}	{"ok": true, "planes": 15}
50	3	2026-11-12 20:16:41.85916+00	validador	validacion	plan#1		{"ok": true, "brechas_sin_plan": [], "se_sin_verificacion": []}
51	3	2026-11-12 20:16:41.914309+00	orquestador	fase	completada		Plan de acciones correctivas listo para seguimiento
\.


--
-- Name: accion_id_seq; Type: SEQUENCE SET; Schema: public; Owner: pims
--

SELECT pg_catalog.setval('public.accion_id_seq', 30, true);


--
-- Name: evaluacion_id_seq; Type: SEQUENCE SET; Schema: public; Owner: pims
--

SELECT pg_catalog.setval('public.evaluacion_id_seq', 3, true);


--
-- Name: evidencia_id_seq; Type: SEQUENCE SET; Schema: public; Owner: pims
--

SELECT pg_catalog.setval('public.evidencia_id_seq', 8, true);


--
-- Name: organizacion_id_seq; Type: SEQUENCE SET; Schema: public; Owner: pims
--

SELECT pg_catalog.setval('public.organizacion_id_seq', 3, true);


--
-- Name: plan_accion_id_seq; Type: SEQUENCE SET; Schema: public; Owner: pims
--

SELECT pg_catalog.setval('public.plan_accion_id_seq', 15, true);


--
-- Name: resultado_control_id_seq; Type: SEQUENCE SET; Schema: public; Owner: pims
--

SELECT pg_catalog.setval('public.resultado_control_id_seq', 66, true);


--
-- Name: seguimiento_plan_id_seq; Type: SEQUENCE SET; Schema: public; Owner: pims
--

SELECT pg_catalog.setval('public.seguimiento_plan_id_seq', 1, false);


--
-- Name: tratamiento_id_seq; Type: SEQUENCE SET; Schema: public; Owner: pims
--

SELECT pg_catalog.setval('public.tratamiento_id_seq', 12, true);


--
-- Name: traza_agente_id_seq; Type: SEQUENCE SET; Schema: public; Owner: pims
--

SELECT pg_catalog.setval('public.traza_agente_id_seq', 51, true);


--
-- Name: accion accion_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.accion
    ADD CONSTRAINT accion_pkey PRIMARY KEY (id);


--
-- Name: control control_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.control
    ADD CONSTRAINT control_pkey PRIMARY KEY (id);


--
-- Name: evaluacion evaluacion_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.evaluacion
    ADD CONSTRAINT evaluacion_pkey PRIMARY KEY (id);


--
-- Name: evidencia evidencia_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.evidencia
    ADD CONSTRAINT evidencia_pkey PRIMARY KEY (id);


--
-- Name: organizacion organizacion_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.organizacion
    ADD CONSTRAINT organizacion_pkey PRIMARY KEY (id);


--
-- Name: plan_accion plan_accion_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.plan_accion
    ADD CONSTRAINT plan_accion_pkey PRIMARY KEY (id);


--
-- Name: plan_brecha plan_brecha_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.plan_brecha
    ADD CONSTRAINT plan_brecha_pkey PRIMARY KEY (plan_id, resultado_id);


--
-- Name: resultado_control resultado_control_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.resultado_control
    ADD CONSTRAINT resultado_control_pkey PRIMARY KEY (id);


--
-- Name: seguimiento_plan seguimiento_plan_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.seguimiento_plan
    ADD CONSTRAINT seguimiento_plan_pkey PRIMARY KEY (id);


--
-- Name: tratamiento tratamiento_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.tratamiento
    ADD CONSTRAINT tratamiento_pkey PRIMARY KEY (id);


--
-- Name: traza_agente traza_agente_pkey; Type: CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.traza_agente
    ADD CONSTRAINT traza_agente_pkey PRIMARY KEY (id);


--
-- Name: accion accion_plan_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.accion
    ADD CONSTRAINT accion_plan_id_fkey FOREIGN KEY (plan_id) REFERENCES public.plan_accion(id);


--
-- Name: evaluacion evaluacion_organizacion_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.evaluacion
    ADD CONSTRAINT evaluacion_organizacion_id_fkey FOREIGN KEY (organizacion_id) REFERENCES public.organizacion(id);


--
-- Name: evidencia evidencia_organizacion_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.evidencia
    ADD CONSTRAINT evidencia_organizacion_id_fkey FOREIGN KEY (organizacion_id) REFERENCES public.organizacion(id);


--
-- Name: plan_accion plan_accion_evaluacion_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.plan_accion
    ADD CONSTRAINT plan_accion_evaluacion_id_fkey FOREIGN KEY (evaluacion_id) REFERENCES public.evaluacion(id);


--
-- Name: plan_brecha plan_brecha_plan_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.plan_brecha
    ADD CONSTRAINT plan_brecha_plan_id_fkey FOREIGN KEY (plan_id) REFERENCES public.plan_accion(id);


--
-- Name: plan_brecha plan_brecha_resultado_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.plan_brecha
    ADD CONSTRAINT plan_brecha_resultado_id_fkey FOREIGN KEY (resultado_id) REFERENCES public.resultado_control(id);


--
-- Name: resultado_control resultado_control_control_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.resultado_control
    ADD CONSTRAINT resultado_control_control_id_fkey FOREIGN KEY (control_id) REFERENCES public.control(id);


--
-- Name: resultado_control resultado_control_evaluacion_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.resultado_control
    ADD CONSTRAINT resultado_control_evaluacion_id_fkey FOREIGN KEY (evaluacion_id) REFERENCES public.evaluacion(id);


--
-- Name: resultado_control resultado_control_tratamiento_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.resultado_control
    ADD CONSTRAINT resultado_control_tratamiento_id_fkey FOREIGN KEY (tratamiento_id) REFERENCES public.tratamiento(id);


--
-- Name: seguimiento_plan seguimiento_plan_plan_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.seguimiento_plan
    ADD CONSTRAINT seguimiento_plan_plan_id_fkey FOREIGN KEY (plan_id) REFERENCES public.plan_accion(id);


--
-- Name: tratamiento tratamiento_organizacion_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.tratamiento
    ADD CONSTRAINT tratamiento_organizacion_id_fkey FOREIGN KEY (organizacion_id) REFERENCES public.organizacion(id);


--
-- Name: traza_agente traza_agente_evaluacion_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: pims
--

ALTER TABLE ONLY public.traza_agente
    ADD CONSTRAINT traza_agente_evaluacion_id_fkey FOREIGN KEY (evaluacion_id) REFERENCES public.evaluacion(id);


--
-- PostgreSQL database dump complete
--

\unrestrict YCYLwo2kYQZk0wvNd4UA1DGz1uqISrXi9d9EzodoGsTqgJdq1NDDgREFjfveLCI

