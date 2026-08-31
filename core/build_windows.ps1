# ============================================================================
#  Dhavant Croissance - Build Windows (.exe) via PowerShell
#  Génère dist\DhavantCroissance.exe
# ============================================================================
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

if ($PSScriptRoot -like '\\*') {
    Write-Host "[ATTENTION] Dossier réseau/UNC détecté : $PSScriptRoot" -ForegroundColor Yellow
    Write-Host "  La compilation peut fonctionner mais sera LENTE et peut échouer." -ForegroundColor Yellow
    Write-Host "  Copiez plutôt le dossier 'core' vers un dossier local Windows" -ForegroundColor Yellow
    Write-Host "  (ex: C:\Bureau\church\core) puis relancez ce script." -ForegroundColor Yellow
    Write-Host ""
}

Write-Host "[1/3] Vérification de Python..." -ForegroundColor Cyan
python --version
if ($LASTEXITCODE -ne 0) {
    throw "Python introuvable. Installez Python 3.12+ depuis https://python.org"
}

Write-Host "[2/3] Fermeture des anciennes instances de l'application..." -ForegroundColor Cyan
# Si l'ancien .exe tourne encore, le fichier est verrouillé et la compilation
# échoue avec "PermissionError: [WinError 32]".
Get-Process -Name DhavantCroissance, ChurchApp -ErrorAction SilentlyContinue | Stop-Process -Force
Write-Host ""

Write-Host "[3/3] Installation des dépendances de build..." -ForegroundColor Cyan
python -m pip install --quiet -r requirements-build.txt
if ($LASTEXITCODE -ne 0) {
    throw "Échec de l'installation des dépendances."
}

Write-Host "[4/4] Compilation du .exe (one-file, sans console)..." -ForegroundColor Cyan
python -m PyInstaller --noconfirm --clean ChurchApp-desktop.spec
if ($LASTEXITCODE -ne 0) {
    throw "La compilation a échoué. Si l'erreur indique 'PermissionError: [WinError 32]' ou 'fichier utilisé par un autre processus', fermez DhavantCroissance.exe puis relancez ce script."
}

Write-Host "`n============================================================" -ForegroundColor Green
Write-Host " OK - Exécutable généré : dist\DhavantCroissance.exe" -ForegroundColor Green
Write-Host "============================================================"