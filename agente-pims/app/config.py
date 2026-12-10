import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def _db_url() -> str:
    url = os.getenv("DATABASE_URL")
    if not url:
        # Desarrollo local sin Docker: SQLite
        return f"sqlite:///{BASE_DIR / 'pims-dev.db'}"
    # SQLAlchemy 2 + psycopg 3
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+psycopg://", 1)
    elif url.startswith("postgresql://"):
        url = url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "cambia-esta-clave-en-produccion")
    SQLALCHEMY_DATABASE_URI = _db_url()
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}

    # Sesión segura (S2/S3: cifrado en tránsito y protección de la sesión)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.getenv("SESSION_COOKIE_SECURE", "false").lower() == "true"

    ADMIN_USER = os.getenv("ADMIN_USER", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin")

    # Proveedor del modelo: gemini (gratuito) | anthropic (Claude) | openai_compat (Groq, OpenRouter, Ollama)
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini").lower()
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")
    LLM_BASE_URL = os.getenv("LLM_BASE_URL", "")
    LLM_API_KEY = os.getenv("LLM_API_KEY", "")
    LLM_MODEL = os.getenv("LLM_MODEL", "")
    # minimal | low | medium | high (vacío = valor por defecto del modelo)
    LLM_REASONING_EFFORT = os.getenv("LLM_REASONING_EFFORT", "medium")
    # Segundos mínimos entre llamadas (límite de solicitudes por minuto del plan gratuito)
    LLM_MIN_INTERVAL = float(os.getenv("LLM_MIN_INTERVAL", "6"))

    # Agentes (Claude)
    ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-opus-5-5")
    AGENT_EFFORT = os.getenv("AGENT_EFFORT", "high")
    AGENT_MAX_TURNS = int(os.getenv("AGENT_MAX_TURNS", "60"))
    AGENT_USE_FALLBACKS = os.getenv("AGENT_USE_FALLBACKS", "true").lower() == "true"
    VALIDATION_RETRIES = int(os.getenv("VALIDATION_RETRIES", "2"))

    SKILLS_DIR = Path(os.getenv("SKILLS_DIR", BASE_DIR / "skills"))
    # Base documental del chat (docs/docs_para_modelo): textos + bitácora CAPA estructurada
    CONOCIMIENTO_DIR = Path(os.getenv("CONOCIMIENTO_DIR", BASE_DIR.parent / "docs" / "docs_para_modelo"))
    CHAT_MAX_TURNOS = int(os.getenv("CHAT_MAX_TURNOS", "12"))
    CHAT_HISTORIAL = int(os.getenv("CHAT_HISTORIAL", "10"))  # mensajes previos que recibe el agente
