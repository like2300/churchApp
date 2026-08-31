@echo off
REM ============================================================================
REM  Dhavant Croissance - Build Windows (.exe)
REM  Compile ChurchApp-desktop.spec en dist\DhavantCroissance.exe
REM ============================================================================
setlocal
REM pushd accepte les chemins UNC (\\wsl.localhost, \\reseau...) en les
REM montant sur une lettre de lecteur. cd /d, lui, echoue sur les UNC.
pushd "%~dp0" >nul 2>&1
if errorlevel 1 goto :err_pushd

echo.
echo ============================================
echo  Dhavant Croissance - Build Windows
echo ============================================
echo  Dossier de travail : %CD%
echo.

REM Avertissement si le dossier est reseau/UNC, ex: \\wsl.localhost\... 
echo %~dp0 | findstr /L /C:"\\\\" >nul
if errorlevel 1 goto :check_python
echo [ATTENTION] Dossier reseau/UNC detecte.
echo.
echo   La compilation fonctionnera mais sera LENTE et peut echouer.
echo   Il est recommande de copier le dossier 'core' vers un dossier
echo   local Windows, par exemple  C:\Bureau\church\core ,
echo   puis de lancer ce script a partir de la.
echo   Le .exe final doit de toute facon etre distribue depuis un disque local.
echo.

:check_python
echo [1/3] Verification de Python...
python --version >nul 2>&1
if errorlevel 1 goto :err_python

echo [2/3] Fermeture des anciennes instances de l'application...
REM Si l'ancien .exe tourne encore, le fichier est verrouille et la
REM compilation echoue avec "PermissionError: [WinError 32]".
taskkill /IM DhavantCroissance.exe /F >nul 2>&1
taskkill /IM ChurchApp.exe /F >nul 2>&1
echo.

echo [3/3] Installation des dependances de build...
python -m pip install --quiet -r requirements-build.txt
if errorlevel 1 goto :err_pip

echo [4/4] Compilation du .exe, un seul fichier sans console...
python -m PyInstaller --noconfirm --clean ChurchApp-desktop.spec
if errorlevel 1 goto :err_build

echo.
echo ============================================================================
echo  OK - Executable genere : %CD%\dist\DhavantCroissance.exe
echo ============================================================================
popd
pause
exit /b 0

:err_pushd
echo [ERREUR] Impossible d'acceder au dossier : %~dp0
pause
exit /b 1

:err_python
echo [ERREUR] Python introuvable. Installez Python 3.12+ depuis python.org
popd
pause
exit /b 1

:err_pip
echo [ERREUR] Echec de l'installation des dependances.
popd
pause
exit /b 1

:err_build
echo [ERREUR] La compilation a echoue.
echo.
echo   Si l'erreur indique "PermissionError: [WinError 32]" ou
echo   "fichier utilise par un autre processus", fermez l'application
echo   DhavantCroissance.exe puis relancez ce script.
popd
pause
exit /b 1