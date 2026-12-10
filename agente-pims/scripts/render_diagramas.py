"""Renderiza los diagramas HTML de scripts/diagramas a JPG (entregables 2 y 3) con Chrome/Edge headless.
Uso: python scripts/render_diagramas.py      (requiere Pillow)
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops

sys.path.insert(0, str(Path(__file__).parent))
from capturas_chat import navegador  # noqa: E402

AQUI = Path(__file__).parent / "diagramas"
SALIDA = Path(__file__).resolve().parents[2] / "entregables"
ESTATICOS = Path(__file__).resolve().parents[1] / "app" / "static" / "diagramas"  # página /arquitectura de la app
DIAGRAMAS = {"arquitectura.html": ("2_Arquitectura_tecnica_MAS_GB6_Acciones_Correctivas.jpg", 2400),
             "estructura.html": ("3_Estructura_del_proyecto_GB6_Acciones_Correctivas.jpg", 1700)}


def render(html: Path, jpg: Path, ancho: int):
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / "d.png"
        subprocess.run([navegador(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                        f"--user-data-dir={Path(tmp) / 'perfil'}", "--force-device-scale-factor=1",
                        f"--window-size={ancho},3200", f"--screenshot={png}", html.resolve().as_uri()],
                       check=True, capture_output=True, timeout=120)
        im = Image.open(png).convert("RGB")
        fondo = Image.new("RGB", im.size, im.getpixel((im.width - 2, im.height - 2)))
        caja = ImageChops.difference(im, fondo).getbbox()
        if caja:
            im = im.crop((0, 0, im.width, min(im.height, caja[3] + 24)))
        im.save(jpg, "JPEG", quality=92, optimize=True)
        print(jpg, im.size)


if __name__ == "__main__":
    SALIDA.mkdir(exist_ok=True)
    ESTATICOS.mkdir(exist_ok=True)
    for nombre, (salida, ancho) in DIAGRAMAS.items():
        if (AQUI / nombre).exists():
            render(AQUI / nombre, SALIDA / salida, ancho)
            shutil.copy2(AQUI / nombre, ESTATICOS / nombre)
