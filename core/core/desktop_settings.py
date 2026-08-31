"""Configuration Django dédiée à l'application Desktop embarquée.

Hérite de la configuration principale mais force:
  - une base de données SQLite locale et persistante (%LOCALAPPDATA%\\ChurchApp)
  - des hôtes restreints à localhost
  - un déploiement en mode DEBUG local (service uniquement sur 127.0.0.1)
"""
import os
from pathlib import Path

from .settings import *  # noqa: F401,F403  (importe BASE_DIR, DATABASES, etc.)

# Dossier de données persistant (DB + logs). Positionné par desktop.py avant
# tout import Django.
DATA_DIR = Path(os.environ.get("CHURCHAPP_DATA_DIR", BASE_DIR))
os.makedirs(DATA_DIR, exist_ok=True)

DATABASES["default"]["NAME"] = str(DATA_DIR / "db.sqlite3")

ALLOWED_HOSTS = ["127.0.0.1", "localhost", "testserver"]

DEBUG = True

CSRF_TRUSTED_ORIGINS = []

SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
SECURE_PROXY_SSL_HEADER = None