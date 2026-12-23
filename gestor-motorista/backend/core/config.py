"""Variáveis de ambiente e constantes compartilhadas."""
from dotenv import load_dotenv
load_dotenv()
import os

_ALLOWED_ORIGINS = [
    "https://gestor-motorista-production.up.railway.app",
    "https://painel-ia-f357.onrender.com",
    "http://localhost:8080",
    "http://localhost:3000",
]

# ── Push (VAPID) ──
VAPID_PUBLIC_KEY  = os.getenv("VAPID_PUBLIC_KEY", "")
VAPID_PRIVATE_KEY = os.getenv("VAPID_PRIVATE_KEY", "")
VAPID_EMAIL       = os.getenv("VAPID_EMAIL", "mailto:admin@painelia.app")

# ── WhatsApp / Evolution API ──
ANTHROPIC_KEY = os.getenv("GEMINI_API_KEY", "")
EVOLUTION_URL = os.getenv("EVOLUTION_URL", "")
EVOLUTION_KEY = os.getenv("EVOLUTION_KEY", "")
EVOLUTION_INSTANCE = os.getenv("EVOLUTION_INSTANCE", "painel")


def hoje_brasil():
    import datetime as _dt
    return (_dt.datetime.utcnow() - _dt.timedelta(hours=3)).date()
