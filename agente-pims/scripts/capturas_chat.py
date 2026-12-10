"""Entregable 4: capturas de lo que el Grupo B6 pregunta a su agente y lo que responde, en un .docx.

Dos modos (ejecutar desde agente-pims/, con el .env cargado):
  python scripts/capturas_chat.py --preguntar        hace las preguntas sugeridas al agente real (LLM del .env),
                                                     una conversación por pregunta, y luego captura
  python scripts/capturas_chat.py --conversaciones 3 5 7   captura conversaciones ya existentes del chat
Opciones: --ciclo N (vincula el ciclo de Remedia), --salida ruta.docx, --preguntas archivo.txt (una por línea)

Las capturas son de la pantalla real del chat (/chat/<id>?captura=1) renderizada con Microsoft Edge o Chrome en modo
headless. No inventa respuestas: si una respuesta falló, la captura lo muestra.
Requiere: python-docx y Pillow (solo para este script).
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

from dotenv import load_dotenv

RAIZ_APP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ_APP))
load_dotenv(RAIZ_APP / ".env")

NAVEGADORES = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
               r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
               "/usr/bin/chromium", "/usr/bin/google-chrome", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]


def navegador() -> str:
    for n in NAVEGADORES:
        if Path(n).exists():
            return n
    for n in ("msedge", "chromium", "google-chrome", "chrome"):
        if shutil.which(n):
            return shutil.which(n)
    sys.exit("No se encontró Edge ni Chrome para tomar las capturas.")


def html_autonomo(cliente, ruta: str, css: str) -> str:
    """Página del chat con el CSS en línea y sin scripts externos (los mensajes se pintan con su propio JS)."""
    html = cliente.get(ruta).get_data(as_text=True)
    html = re.sub(r'<link rel="stylesheet"[^>]+>', f"<style>{css}</style>", html)
    return html.replace("<footer>", '<footer style="display:none">')


def capturar(html: str, png: Path, ancho=1100, alto=4000):
    from PIL import Image, ImageChops
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "pagina.html"
        f.write_text(html, encoding="utf-8")
        # Perfil temporal propio: si el navegador ya está abierto, sin él la orden se delega y no captura
        subprocess.run([navegador(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--user-data-dir={Path(tmp) / 'perfil'}", "--no-first-run",
                        "--force-device-scale-factor=1.5", f"--window-size={ancho},{alto}",
                        f"--screenshot={png}", f.as_uri()], check=True, capture_output=True, timeout=90)
    im = Image.open(png).convert("RGB")
    fondo = Image.new("RGB", im.size, im.getpixel((im.width - 2, im.height - 2)))
    caja = ImageChops.difference(im, fondo).getbbox()
    if caja:
        im = im.crop((0, 0, im.width, min(im.height, caja[3] + 30)))
    im.save(png)


def armar_docx(items, salida: Path, ciclo_txt: str, anexos=()):
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Cm, Pt, RGBColor
    d = Document()
    for s in d.sections:
        s.left_margin = s.right_margin = Cm(1.8)
    p = d.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA")
    r.bold, r.font.size, r.font.color.rgb = True, Pt(13), RGBColor(0x1F, 0x3A, 0x5F)
    d.add_heading("Sistema multiagente PIMS — Grupo B6: Acciones Correctivas", level=1)
    d.add_paragraph("Entregable 4: capturas de pantalla de las consultas del grupo a su agente (Consultor CAPA de "
                    "Remedia) y de las respuestas que este da.")
    t = d.add_table(rows=0, cols=2)
    t.style = "Light Grid Accent 1"
    for k, v in [("Agente", "Consultor CAPA (chat de Remedia) — herramientas: buscar_documentos, leer_documento, "
                            "consultar_capas, ver_hallazgos, estado_remedia, consultar_referencia"),
                 ("Base documental", "docs/docs_para_modelo (procedimientos GB6, bitácora CAPA, AUD-2026-004, "
                                     "registros sintéticos UNSA)"),
                 ("Ciclo de Remedia vinculado", ciclo_txt), ("Fecha de las capturas", date.today().isoformat()),
                 ("Naturaleza de los datos", "Sintéticos (caso académico UNSA)")]:
        c = t.add_row().cells
        c[0].text, c[1].text = k, v
    for i, (pregunta, png, n_tools, fuentes) in enumerate(items, 1):
        d.add_page_break()
        d.add_heading(f"Consulta {i}", level=2)
        p = d.add_paragraph()
        p.add_run("Pregunta del grupo: ").bold = True
        p.add_run(pregunta)
        d.add_picture(str(png), width=Cm(17.4))
        cap = d.add_paragraph(f"Captura {i}. Respuesta del agente · herramientas usadas: {n_tools} · fuentes: "
                              f"{', '.join(fuentes) or '—'}")
        cap.runs[0].italic, cap.runs[0].font.size = True, Pt(9)
    for i, (titulo, png, nota) in enumerate(anexos, 1):
        d.add_page_break()
        d.add_heading(f"Anexo {i}. {titulo}", level=2)
        d.add_paragraph(nota)
        d.add_picture(str(png), width=Cm(17.4))
    d.save(salida)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preguntar", action="store_true")
    ap.add_argument("--conversaciones", nargs="*", type=int, default=[])
    ap.add_argument("--preguntas")
    ap.add_argument("--ciclo", type=int)
    ap.add_argument("--salida", default=str(RAIZ_APP.parent / "entregables" / "4_Capturas_agente_GB6_Acciones_Correctivas.docx"))
    a = ap.parse_args()

    from app import create_app, routes
    from app.agentes.chat import responder, titulo_de
    from app.extensions import db
    from app.models import Conversacion, Evaluacion, MensajeChat

    app = create_app(marcar_huerfanas=False)
    css = (RAIZ_APP / "app" / "static" / "estilo.css").read_text(encoding="utf-8")
    ids = list(a.conversaciones)
    with app.app_context():
        if a.preguntar:
            preguntas = (Path(a.preguntas).read_text(encoding="utf-8").splitlines() if a.preguntas
                         else routes.PREGUNTAS_SUGERIDAS)
            for q in [x.strip() for x in preguntas if x.strip()]:
                conv = Conversacion(titulo=titulo_de(q), evaluacion_id=a.ciclo)
                db.session.add(conv)
                db.session.commit()
                db.session.add(MensajeChat(conversacion_id=conv.id, rol="user", texto=q))
                m = MensajeChat(conversacion_id=conv.id, rol="assistant", estado="pendiente")
                db.session.add(m)
                db.session.commit()
                print(f"Preguntando (conversación #{conv.id}): {q}")
                responder(m.id)
                db.session.refresh(m)
                print(f"  -> {m.estado}, {len(m.herramientas or [])} herramientas")
                ids.append(conv.id)
        if not ids:
            sys.exit("Indique --preguntar o --conversaciones N …")
        ev = db.session.get(Evaluacion, a.ciclo) if a.ciclo else None
        ciclo_txt = f"#{ev.id} · {ev.organizacion.nombre}" if ev else "Ninguno (solo base documental)"

        cli = app.test_client()
        with cli.session_transaction() as s:
            s["usuario"] = app.config["ADMIN_USER"]
        carpeta = Path(tempfile.mkdtemp(prefix="capturas-gb6-"))
        items = []
        for cid in ids:
            conv = db.session.get(Conversacion, cid)
            html = html_autonomo(cli, f"/chat/{cid}?captura=1", css)
            png = carpeta / f"chat-{cid}.png"
            capturar(html, png)
            ult = [m for m in conv.mensajes if m.rol == "assistant"]
            fuentes = sorted({f for m in ult for f in (m.fuentes or [])})
            n_tools = sum(len(m.herramientas or []) for m in ult)
            primera = next((m.texto for m in conv.mensajes if m.rol == "user"), conv.titulo)
            items.append((primera, png, n_tools, fuentes))
            print(f"Captura: {png}")
        anexos = []
        if ev:  # el análisis se hace en la interfaz: se adjunta la vista del ciclo
            html = html_autonomo(cli, f"/ciclos/{ev.id}", css)
            html = re.sub(r'<meta http-equiv="refresh"[^>]*>', "", html)
            html = html.replace("<details class=\"plan\"", "<details open class=\"plan\"", 2)
            png = carpeta / f"ciclo-{ev.id}.png"
            capturar(html, png, ancho=1300, alto=9000)
            anexos.append(("Análisis del ciclo en la interfaz de Remedia", png,
                           f"Vista del ciclo #{ev.id} ({ev.informe_origen}): tablero, semáforo RAG, presupuesto, "
                           "procedimiento GB6-PRC-NC-01 y los planes generados por el agente planificador."))
            print(f"Captura del ciclo: {png}")
    salida = Path(a.salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    armar_docx(items, salida, ciclo_txt, anexos)
    print(f"Documento: {salida}")


if __name__ == "__main__":
    main()
