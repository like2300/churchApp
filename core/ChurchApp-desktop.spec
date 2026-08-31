# -*- mode: python ; coding: utf-8 -*-
# ChurchApp — Spec PyInstaller Windows (desktop.py, fenêtre native)
# Construit: dist/ChurchApp.exe  (ONE-FILE, sans console, icône incluse)

from PyInstaller.utils.hooks import collect_submodules, collect_all, collect_data_files
import os

# --- Modules cachés Django / Unfold ---
hiddenimports = [
    'django.core.management.commands.runserver',
    'django.core.management.commands.migrate',
    'django.core.management.commands.flush',
    'django.core.management.commands.check',
    'django.core.wsgi',
    'django.template.backends.django',
    'django.template.backends.jinja2',
    'core.settings',
    'core.desktop_settings',
    'core.urls',
    'core.views',
    'church',
    'church.urls',
    'church.views',
    'church.models',
    'church.forms',
    'church.admin',
    'church.apps',
    'church.context_processors',
    'church.dashboards',
    'church.sitemaps',
    'whitenoise',
    'whitenoise.middleware',
]

# Collections complètes (code + données + binaires natives)
_datas = []
for pkg in ['django', 'django_unfold', 'unfold', 'whitenoise', 'PIL', 'webview']:
    try:
        _d, _b, _h = collect_all(pkg)
        hiddenimports += _h
        _datas += _d + _b
    except Exception:
        _datas += collect_data_files(pkg)

datas = _datas

# Données du projet
base = os.path.abspath('.')
datas.append((os.path.join(base, 'church'), 'church'))
datas.append((os.path.join(base, 'core'), 'core'))
datas.append((os.path.join(base, 'templates'), 'templates'))
datas.append((os.path.join(base, 'static'), 'static'))
datas.append((os.path.join(base, 'staticfiles'), 'staticfiles'))
datas.append((os.path.join(base, 'manage.py'), '.'))
datas.append((os.path.join(base, 'db.sqlite3'), '.'))
datas.append((os.path.join(base, 'church.ico'), '.'))

a = Analysis(
    ['desktop.py'],
    pathex=['.'],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'numpy', 'pandas', 'scipy', 'matplotlib', 'sklearn',
        'tensorflow', 'torch', 'IPython', 'jupyter', 'bokeh',
        'matplotlib.backends', 'PyQt5', 'PyQt6', 'PySide2', 'PySide6',
    ],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='DhavantCroissance',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,          # --windowed : pas de console MSDOS
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=os.path.join(base, 'church.ico'),
)