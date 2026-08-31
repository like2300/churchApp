#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dhavant Croissance — Launcher Desktop natif (Windows .exe).

Lance le serveur Django embarqué sur un port local libre, puis affiche
l'application dans une fenêtre native via pywebview / CustomTkinter.
"""
import os
import sys
import socket
import shutil
import threading
import time
import webbrowser
import logging
from pathlib import Path

# --- Réglages de base -----------------------------------------------------
APP_NAME = "Dhavant Croissance"
APP_ID = "ChurchApp"
# Plage de ports "rares" (obscurs) pour éviter les conflits avec les ports courants.
PORT_BASE = 13948
PORT_MAX = 14200
DATA_DIR_ENV = "CHURCHAPP_DATA_DIR"
DJANGO_SETTINGS_ENV = "DJANGO_SETTINGS_MODULE"

logger = logging.getLogger("desktop")


def resource_path(relative):
    """Chemin d'une ressource embarquée (fonctionne aussi en mode PyInstaller)."""
    if getattr(sys, "frozen", False):
        base = Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent))
    else:
        base = Path(__file__).resolve().parent
    return base / relative


def data_dir():
    """Dossier persistant local : DB + logs pour l'application Desktop."""
    if getattr(sys, "frozen", False):
        base = os.environ.get("LOCALAPPDATA") or str(Path.home())
        path = Path(base) / APP_ID
    else:
        path = resource_path(".")   # en dev : à côté de manage.py
    path.mkdir(parents=True, exist_ok=True)
    return path


def is_port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(("127.0.0.1", port))
            return False
        except OSError:
            return True


def find_free_port():
    """Port libre dans une plage rare (peu utilisée par d'autres logiciels)."""
    for port in range(PORT_BASE, PORT_MAX + 1):
        if not is_port_in_use(port):
            return port
    # Filet de sécurité : port attribué dynamiquement par l'OS.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_for_server(port, timeout=60):
    end = time.time() + timeout
    while time.time() < end:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            try:
                s.connect(("127.0.0.1", port))
                return True
            except OSError:
                time.sleep(0.5)
    return False


# --- Serveur Django --------------------------------------------------------
class DjangoServer(threading.Thread):
    """Serveur Django exécuté en arrière-plan, totalement transparent."""

    def __init__(self, port, data_dir, on_error=None):
        super().__init__(daemon=True, name="django-server")
        self.port = port
        self.data_dir = data_dir
        self.on_error = on_error or (lambda e: None)
        self.started = threading.Event()

    def verify_local_sqlite(self):
        """Garantit que l'application ne tourne QUE sur une base SQLite locale."""
        from django.conf import settings
        from django.db import connection

        if connection.vendor != "sqlite":
            raise RuntimeError(
                f"Base de données non-SQLite configurée : {connection.vendor}. "
                "L'application Desktop doit fonctionner uniquement avec SQLite local."
            )
        db_path = Path(str(settings.DATABASES["default"]["NAME"])).resolve()
        expected = (self.data_dir / "db.sqlite3").resolve()
        if db_path != expected:
            raise RuntimeError(
                f"La base n'est pas dans le dossier local : {db_path}. "
                "L'application Desktop doit utiliser "
                f"%LOCALAPPDATA%\\ChurchApp\\db.sqlite3 ({expected})."
            )

    def run(self):
        try:
            # journal dans le dossier local
            log_file = open(self.data_dir / "django.log", "w", encoding="utf-8")
            if sys.stdout is None:
                sys.stdout = log_file
            if sys.stderr is None:
                sys.stderr = log_file

            os.environ[DJANGO_SETTINGS_ENV] = "core.desktop_settings"
            os.environ[DATA_DIR_ENV] = str(self.data_dir)

            import django
            from django.core.management import execute_from_command_line

            django.setup()

            # Garde-fou : refuse de démarrer si le mode "SQLite local" est cassé.
            self.verify_local_sqlite()

            # Applique les éventuelles migrations manquantes sur la base locale.
            # Sur la base embarquée (déjà migrée) : opération sans effet.
            execute_from_command_line(["manage.py", "migrate", "--noinput"])

            self.started.set()
            sys.argv = [
                "manage.py",
                "runserver",
                f"127.0.0.1:{self.port}",
                "--noreload",
                "--insecure",
            ]
            execute_from_command_line(sys.argv)
        except SystemExit:
            pass
        except Exception as exc:  # noqa: BLE001
            logger.exception("Django a échoué au démarrage")
            self.on_error(exc)


# --- Initialisation / migration de la base de données locale ----------------
def prepare_local_db(data_dir):
    """Copie la base embarquée vers le dossier local au premier lancement."""
    target = data_dir / "db.sqlite3"
    if target.exists():
        return target
    bundled = resource_path("db.sqlite3")
    if bundled.exists():
        shutil.copy2(bundled, target)
    return target


# --- Fenêtre native ---------------------------------------------------------
def build_window(port, icon_path):
    """Ouvre la fenêtre native avec le composant web embarqué."""
    url = f"http://127.0.0.1:{port}"
    try:
        import webview  # pywebview

        WebWindow = webview.create_window(
            APP_NAME,
            url,
            width=1280,
            height=820,
            min_size=(900, 600),
            resizable=True,
            easy_drag=True,
            background_color="#ffffff",
        )
        webview.start()
        return WebWindow
    except Exception as exc:  # noqa: BLE001
        logger.warning("pywebview indisponible, bascule navigateur : %s", exc)

    # Repli : ouvrir dans le navigateur par défaut.
    try:
        webbrowser.open(url, new=2)
    except Exception:  # noqa: BLE001
        logger.warning("Impossible d'ouvrir le navigateur")

    return None


def show_error(title, message):
    try:
        import tkinter as tk
        from tkinter import messagebox

        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(title, message)
        root.destroy()
    except Exception:  # noqa: BLE001
        print(f"{title}: {message}", file=sys.stderr)


# --- Point d'entrée ---------------------------------------------------------
def install_excepthook(log_dir):
    """Capture toute erreur non gérée : journal local + boîte de dialogue."""

    def excepthook(exc_type, exc, tb):
        import traceback

        log_dir.mkdir(parents=True, exist_ok=True)
        try:
            with open(log_dir / "error.log", "a", encoding="utf-8") as f:
                traceback.print_exception(exc_type, exc, tb, file=f)
        except Exception:  # noqa: BLE001
            pass
        show_error(
            "Erreur inattendue",
            f"{exc_type.__name__}: {exc}\n\nDétails dans:\n{log_dir / 'error.log'}",
        )

    sys.excepthook = excepthook


def main():
    # Environnement Windows sans console : PyInstaller met ces flux à None.
    if sys.stdout is None:
        sys.stdout = open(os.devnull, "w", encoding="utf-8")
    if sys.stderr is None:
        sys.stderr = open(os.devnull, "w", encoding="utf-8")

    data_path = data_dir()
    install_excepthook(data_path)
    dbolt = prepare_local_db(data_path)

    if not dbolt.exists():
        show_error(
            "Base de données manquante",
            "Le fichier db.sqlite3 est introuvable dans le paquet.",
        )
        return

    port = find_free_port()
    server = DjangoServer(port, data_path, on_error=lambda e: show_error("Erreur Django", str(e)))
    server.start()

    # Attendre que Django écoute vraiment (transparent pour l'utilisateur).
    ready = server.started.wait(60) and wait_for_server(port, 45)

    icon_path = resource_path("church.ico")
    splash = None
    try:
        import customtkinter as ctk

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        splash = ctk.CTk()
        splash.title(APP_NAME)
        splash.geometry("480x240")
        splash.overrideredirect(True)  # fenêtre sans bordure inutile
        splash.attributes("-topmost", True)
        if icon_path.exists():
            try:
                splash.iconbitmap(str(icon_path))
            except Exception:  # noqa: BLE001
                pass
        ctk.CTkLabel(
            splash, text=APP_NAME, font=("Segoe UI", 20, "bold")
        ).pack(expand=True)
    except Exception:  # noqa: BLE001
        splash = None

    if not ready:
        if splash:
            splash.destroy()
        show_error(APP_NAME, "Le serveur interne n'a pas démarré à temps.")
        return

    if splash:
        splash.after(500, lambda: (splash.destroy(), build_window(port, icon_path)))
        splash.mainloop()
    else:
        build_window(port, icon_path)


if __name__ == "__main__":
    main()