"""Base de conocimiento del chat: los documentos de docs/docs_para_modelo (versión en texto) y la bitácora CAPA
estructurada. Búsqueda léxica BM25 sin dependencias externas: suficiente para unas decenas de documentos y
explicable (el agente cita el documento y el fragmento que usó).
"""
import json
import math
import re
import threading
import unicodedata
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from flask import current_app

PALABRAS_VACIAS = set("""a al algo ante con contra de del desde el ella ellos en entre era es esa ese eso esta este
esto estos fue ha han hay la las le les lo los mas me mi muy no nos o otra otro para pero por porque que se segun ser
si sin sobre su sus tambien te tiene un una uno unos y ya cual cuales como cuando donde quien cuanto cuantos cuantas
debe deben puede pueden son estan esta estan tiene tienen""".split())
TAM_FRAGMENTO = 900


def _norm(t: str) -> str:
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def _raiz(w: str) -> str:
    """Raíz aproximada: prefijo de 6 letras (escala/escalamiento, vencida/vencidas). Los códigos quedan intactos."""
    return w if (len(w) <= 6 or any(c.isdigit() or c == "-" for c in w)) else w[:6]


def _tokens(t: str) -> list[str]:
    return [_raiz(w) for w in re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", _norm(t))
            if w not in PALABRAS_VACIAS and len(w) > 1]


@dataclass
class Documento:
    id: str          # nombre del archivo sin extensión (p. ej. GB6-PRC-NC-01-v3.00)
    archivo: str     # ruta del original dentro de docs_para_modelo
    titulo: str
    uso: str
    texto: str


@dataclass
class Fragmento:
    doc: Documento
    desde: int
    texto: str
    tokens: Counter
    largo: int


class BaseConocimiento:
    def __init__(self, carpeta: Path):
        self.carpeta = Path(carpeta)
        self.documentos: dict[str, Documento] = {}
        self.fragmentos: list[Fragmento] = []
        self.df: Counter = Counter()
        self.capas: dict = {}
        self._cargar()

    # ------------------------------------------------------------------ carga e indexación
    def _cargar(self):
        textos = self.carpeta / "texto"
        if textos.is_dir():
            for ruta in sorted(textos.glob("*.md")):
                crudo = ruta.read_text(encoding="utf-8")
                meta, cuerpo = {}, crudo
                m = re.match(r"^---\n(.*?)\n---\n", crudo, re.S)
                if m:
                    for linea in m.group(1).splitlines():
                        k, _, v = linea.partition(":")
                        meta[k.strip()] = v.strip()
                    cuerpo = crudo[m.end():]
                doc = Documento(ruta.stem, meta.get("archivo", ruta.name), meta.get("titulo", ruta.stem),
                                meta.get("uso", ""), cuerpo.strip())
                self.documentos[doc.id] = doc
                self._fragmentar(doc)
        for f in self.fragmentos:
            self.df.update(set(f.tokens))
        self.largo_medio = (sum(f.largo for f in self.fragmentos) / len(self.fragmentos)) if self.fragmentos else 1
        datos = self.carpeta / "datos" / "capas_unsa.json"
        if datos.is_file():
            self.capas = json.loads(datos.read_text(encoding="utf-8"))

    def _fragmentar(self, doc: Documento):
        """Fragmentos de ~900 caracteres cortados en saltos de línea; el título va en cada uno para dar contexto."""
        lineas, actual, desde, pos = doc.texto.split("\n"), [], 0, 0
        for linea in lineas:
            if actual and sum(len(x) + 1 for x in actual) + len(linea) > TAM_FRAGMENTO:
                self._agregar(doc, desde, "\n".join(actual))
                desde, actual = pos, []
            actual.append(linea)
            pos += len(linea) + 1
        if actual:
            self._agregar(doc, desde, "\n".join(actual))

    def _agregar(self, doc, desde, texto):
        toks = _tokens(f"{doc.id} {doc.titulo} {texto}")
        self.fragmentos.append(Fragmento(doc, desde, texto, Counter(toks), len(toks)))

    # ------------------------------------------------------------------ consultas
    def buscar(self, consulta: str, max_resultados: int = 5, documento: str = "") -> list[dict]:
        q = _tokens(consulta)
        if not q:
            return []
        n = len(self.fragmentos)
        k1, b = 1.4, 0.7
        puntajes = []
        for f in self.fragmentos:
            if documento and _norm(documento) not in _norm(f.doc.id):
                continue
            s = 0.0
            for t in q:
                tf = f.tokens.get(t, 0)
                if tf:
                    idf = math.log(1 + (n - self.df[t] + 0.5) / (self.df[t] + 0.5))
                    s += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * f.largo / self.largo_medio))
            # los códigos exactos (CAPA-26-004-04, H-02, GB6-PRC-NC-01) pesan más
            for codigo in re.findall(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+){1,4}", consulta):
                if codigo.lower() in f.texto.lower() or codigo.lower() in f.doc.id.lower():
                    s += 3
            if s > 0:
                puntajes.append((s, f))
        puntajes.sort(key=lambda x: -x[0])
        vistos, salida = Counter(), []
        for s, f in puntajes:
            if vistos[f.doc.id] >= 2:  # máximo dos fragmentos por documento para diversificar
                continue
            vistos[f.doc.id] += 1
            salida.append({"documento": f.doc.id, "titulo": f.doc.titulo, "archivo": f.doc.archivo,
                           "desde": f.desde, "puntaje": round(s, 2), "fragmento": f.texto})
            if len(salida) >= max_resultados:
                break
        return salida

    def leer(self, documento: str, desde: int = 0, largo: int = 6000) -> dict | None:
        doc = self.documentos.get(documento) or next(
            (d for d in self.documentos.values() if _norm(documento) in _norm(d.id)), None)
        if not doc:
            return None
        desde = max(0, int(desde or 0))
        texto = doc.texto[desde:desde + largo]
        siguiente = desde + largo if desde + largo < len(doc.texto) else None
        return {"documento": doc.id, "titulo": doc.titulo, "archivo": doc.archivo, "uso": doc.uso,
                "total_caracteres": len(doc.texto), "desde": desde, "siguiente_desde": siguiente, "texto": texto}

    def catalogo(self) -> list[dict]:
        return [{"documento": d.id, "titulo": d.titulo, "archivo": d.archivo, "uso": d.uso}
                for d in self.documentos.values()]

    def consultar_capas(self, rag="", estado="", responsable="", hallazgo="", texto="", vencidas_al="") -> dict:
        """Filtra la bitácora CAPA; el conteo y los totales los calcula el código, no el modelo."""
        capas = self.capas.get("capas", [])
        corte = date.fromisoformat(vencidas_al) if vencidas_al else None
        sel = []
        for c in capas:
            if rag and _norm(rag) not in _norm(c["rag"]):
                continue
            if estado and _norm(estado) not in _norm(c["estado"]):
                continue
            if responsable and _norm(responsable) not in _norm(f"{c['responsable']} {c['area']} {c['correo']}"):
                continue
            if hallazgo and _norm(hallazgo) != _norm(c["hallazgo"]):
                continue
            if texto and not all(t in _norm(json.dumps(c, ensure_ascii=False)) for t in _tokens(texto)):
                continue
            if corte and not (date.fromisoformat(c["plazo"]) < corte and c["estado"] != "CERRADA"):
                continue
            sel.append(c)
        return {
            "fuente": "docs_para_modelo/datos/capas_unsa.json (GB6-REG-NC-01, sintético)",
            "fecha_corte": self.capas.get("fecha_corte"), "total_bitacora": len(capas), "coincidencias": len(sel),
            "por_rag": dict(Counter(c["rag"] for c in sel)), "por_estado": dict(Counter(c["estado"] for c in sel)),
            "presupuesto_total_soles": sum(c["presupuesto_soles"] for c in sel),
            "avance_promedio": round(sum(c["avance"] for c in sel) / len(sel), 1) if sel else None,
            "capas": sel,
        }

    def hallazgos(self) -> list[dict]:
        return self.capas.get("hallazgos", [])

    def resumen(self) -> dict:
        return {"documentos": len(self.documentos), "fragmentos": len(self.fragmentos),
                "capas": len(self.capas.get("capas", [])), "carpeta": str(self.carpeta)}


_base: BaseConocimiento | None = None
_candado = threading.Lock()


def base(recargar: bool = False) -> BaseConocimiento:
    global _base
    with _candado:
        carpeta = Path(current_app.config["CONOCIMIENTO_DIR"])
        if recargar or _base is None or _base.carpeta != carpeta:
            _base = BaseConocimiento(carpeta)
        return _base
