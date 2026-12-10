"""Prueba del importador de exportes .xlsx del sistema PIMS (auditorías GB3 e incidentes GB4), sin API.
Ejecutar:  python tests/test_xlsx_offline.py
"""
import io
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["DATABASE_URL"] = ""

import openpyxl  # noqa: E402
from test_remedia_offline import ConfigPrueba  # noqa: E402

from app import create_app  # noqa: E402

CAB_AUD = ["Código de auditoría", "Tipo", "Nombre", "Estado", "Fecha de inicio", "Clasificación (hallazgo)",
           "Descripción (hallazgo)", "Evidencia (hallazgo)", "Plan de acción", "Responsable (acción)",
           "Fecha compromiso (acción)", "Estado (acción)", "Avance (acción)"]
CAB_INC = ["Código del incidente", "Nombres", "Correo del representante", "¿Involucra datos personales?",
           "Fecha de detección", "Tipo de incidente", "Estado", "Severidad", "Título", "Descripción", "Asignado a",
           "Tratamiento afectado", "¿Nuevas medidas de seguridad?", "¿Mejoró procedimientos?",
           "Responsable (acción)", "Fecha (acción)", "Descripción (acción)"]


def xlsx(titulo, cabecera, filas) -> bytes:
    wb = openpyxl.Workbook()
    ws = wb.active
    for fila in ([titulo], ["Empresa: UNSA"], ["Generado por: grupob6"], ["Fecha de generación: 07/12/2026 16:36:37"],
                 [], cabecera, *filas):
        ws.append(fila)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def aud(cod, nombre, estado, clas, desc, plan, resp="Ing. Ana Pérez <aperez@unsa.edu.pe>"):
    return [cod, "I", nombre, estado, "2026-09-14", clas, desc, "Evidencia X", plan, resp, "2026-11-20", "O", "35"]


AUDITORIAS = xlsx("REPORTE AUDITORÍAS", CAB_AUD, [
    aud("AUD-2026-013", "Seguimiento 2026", "R", "M", "[AUD-2026-004/H-02] ISO 27701:2025 7.4: cuentas genéricas",
        "Eliminar cuentas TES-GEN"),
    aud("AUD-2026-013", "Seguimiento 2026", "R", "M", "[AUD-2026-004/H-02] ISO 27701:2025 7.4: cuentas genéricas",
        "Cuentas nominativas"),
    aud("AUD-2026-013", "Seguimiento 2026", "R", "N", "[AUD-2026-004/H-01] ISO 27701:2025 6.4: riesgo sin tratar",
        "Enlazar tratamiento"),
    aud("AUD-2026-013", "Seguimiento 2026", "R", "O", "[AUD-2026-004/H-03] ISO 27701:2025 8.2: portal ARCO-P parcial",
        "Completar portabilidad"),
    aud("AUD-2026-009", "Ciclo 2023", "C", "N", "ISO 27701:2019 6.6.2: EIPD vencida", "Renovar EIPD"),
])
INCIDENTES = xlsx("REPORTE INCIDENTES", CAB_INC, [
    ["INC-011", "Rosa Titular", "rosa.titular@gmail.com", "Sí", "2026-11-02", "PH", "P", "H", "Phishing matrícula",
     "Credenciales de un docente capturadas.", "", "Matrícula 2026-II", "Y", "N", "Equipo IAM <iam@unsa.edu.pe>",
     "2026-11-05", "Activar MFA en matrícula"],
    ["INC-011", "Rosa Titular", "rosa.titular@gmail.com", "Sí", "2026-11-02", "PH", "P", "H", "Phishing matrícula",
     "Credenciales de un docente capturadas.", "", "Matrícula 2026-II", "Y", "N", "Ciberseguridad", "2026-11-05",
     "Bloquear dominio falso"],
    ["INC-020", None, None, "Sí", "2025-03-01", "UA", "C", "M", "Cuenta compartida", "Tesorería.", "OSI", "Tesorería",
     "N", "N", "OSI", "2025-03-02", "Revocar"],
    ["INC-021", None, None, "No", "2025-04-01", "OT", "C", "L", "Corte de energía", "Sin datos.", "DUTIC", None,
     "N", "N", "DUTIC", "2025-04-02", "UPS"],
])


def main():
    app = create_app(ConfigPrueba)
    with app.app_context():
        from app import importador_xlsx as ix
        from app.cli import crear_demo_unsa
        from app.extensions import db
        from app.models import Evaluacion

        exp = ix.leer_exporte(AUDITORIAS)
        assert exp["tipo"] == "auditorias" and exp["meta"]["generado por"] == "grupob6"
        lista = ix.auditorias(exp)
        assert [a["codigo"] for a in lista] == ["AUD-2026-013", "AUD-2026-009"] and lista[0]["hallazgos"] == 3
        assert ix.auditoria_por_defecto(lista) == "AUD-2026-013"
        hs = ix.hallazgos_auditoria(exp, "AUD-2026-013")
        assert [(h["codigo"], h["estado"], h["riesgo"]) for h in hs] == [
            ("H-02", "NC", "Alto"), ("H-01", "NC", "Medio"), ("H-03", "P", "Bajo")], hs
        assert hs[0]["controles"] == "ISO 27701:2025 7.4" and "Cuentas nominativas" in hs[0]["recomendacion"]
        assert hs[0]["responsable"] == "Ing. Ana Pérez" and "@" not in hs[0]["recomendacion"]
        assert ix.prefijo_capa("AUD-2026-013") == "CAPA-26-013-R" and ix.prefijo_capa("") == "CAPA-INC-R"

        inc = ix.leer_exporte(INCIDENTES)
        assert inc["tipo"] == "incidentes"
        todos = ix.hallazgos_incidentes(inc)
        assert [h["codigo"] for h in todos] == ["INC-011", "INC-020"]  # INC-021 no involucra datos personales
        assert [h["codigo"] for h in ix.hallazgos_incidentes(inc, solo_abiertos=True)] == ["INC-011"]
        i11 = todos[0]
        assert i11["riesgo"] == "Alto" and "Phishing" in i11["hallazgo"] and "nuevas medidas" in i11["evidencia"]
        assert i11["responsable"] == "Equipo IAM", i11["responsable"]  # sin «Asignado a» toma el de la acción
        volcado = str(todos)
        assert "Rosa Titular" not in volcado and "@" not in volcado, "no debe cargar datos personales ni correos"

        # Por la web
        org = crear_demo_unsa()
        cliente = app.test_client()
        with cliente.session_transaction() as s:
            s["usuario"] = "admin"
            s["csrf"] = "tok"
        assert "importar-xlsx" in cliente.get(f"/organizaciones/{org.id}").get_data(as_text=True)
        r = cliente.post(f"/organizaciones/{org.id}/importar-xlsx", content_type="multipart/form-data", data={
            "csrf": "tok", "aplicar_gb6": "1", "archivo_xlsx": (io.BytesIO(AUDITORIAS), "audits.xlsx")})
        assert r.status_code == 302 and "/ciclos/" in r.headers["Location"], r.headers.get("Location")
        ev = db.session.get(Evaluacion, int(re.search(r"/ciclos/(\d+)", r.headers["Location"]).group(1)))
        assert len(ev.resultados) == 3 and ev.procedimiento == "GB6-PRC-NC-01" and ev.prefijo_capa == "CAPA-26-013-R"
        assert ev.informe_origen.startswith("AUD-2026-013")
        n = Evaluacion.query.count()
        r = cliente.post(f"/organizaciones/{org.id}/importar-xlsx", content_type="multipart/form-data", data={
            "csrf": "tok", "aplicar_gb6": "1", "archivo_xlsx": (io.BytesIO(AUDITORIAS), "audits.xlsx")})
        assert r.headers["Location"].endswith(f"/ciclos/{ev.id}") and Evaluacion.query.count() == n, "duplicado"
        r = cliente.post(f"/organizaciones/{org.id}/importar-xlsx", content_type="multipart/form-data", data={
            "csrf": "tok", "auditoria": "AUD-1999-001", "archivo_xlsx": (io.BytesIO(AUDITORIAS), "audits.xlsx")})
        assert r.status_code == 302 and "/organizaciones/" in r.headers["Location"]  # auditoría inexistente
        r = cliente.post(f"/organizaciones/{org.id}/importar-xlsx", content_type="multipart/form-data", data={
            "csrf": "tok", "solo_datos_personales": "1", "archivo_xlsx": (io.BytesIO(INCIDENTES), "incidents.xlsx")})
        ev2 = db.session.get(Evaluacion, int(re.search(r"/ciclos/(\d+)", r.headers["Location"]).group(1)))
        assert sorted(b.codigo for b in ev2.resultados) == ["INC-011", "INC-020"] and not ev2.procedimiento
        assert cliente.get(f"/ciclos/{ev2.id}").status_code == 200

        # Exporte real del PIMS, si está disponible en el repositorio
        real = Path(__file__).resolve().parents[2] / "docs" / "docs_para_modelo" / "5_Exportes_del_sistema_PIMS"
        extra = ""
        if real.exists():
            for f in real.glob("audits_*.xlsx"):
                e = ix.leer_exporte(f.read_bytes())
                h = ix.hallazgos_auditoria(e, "AUD-2026-013")
                assert len(h) == 8 and {x["codigo"] for x in h} == {f"H-0{i}" for i in range(1, 9)}
                extra += f" · real AUD-2026-013: {len(h)} hallazgos"
            for f in real.glob("incidents_*.xlsx"):
                h = ix.hallazgos_incidentes(ix.leer_exporte(f.read_bytes()))
                assert h and all("@" not in x["recomendacion"] + x["responsable"] for x in h)
                extra += f" · real incidentes con datos personales: {len(h)}"
        print(f"OK xlsx · auditorías {len(lista)} · hallazgos {len(hs)} · incidentes {len(todos)}{extra}")


def test_xlsx_offline():
    main()


if __name__ == "__main__":
    main()
