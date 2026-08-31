@echo off
REM ============================================
REM Church Application - Lanceur
REM ============================================
setlocal

echo.
echo ============================================
echo   Church Application - Demarrage
echo ============================================
echo.

set "EXE=%~dp0dist\DhavantCroissance.exe"
if not exist "%EXE%" set "EXE=%~dp0dist\ChurchApp.exe"

if not exist "%EXE%" (
    echo [ERREUR] Executable non trouve dans : %~dp0dist
    echo.
    echo Veuillez d'abord executer : build_windows.bat
    echo ou lancer directement avec : python desktop.py
    echo.
    pause
    exit /b 1
)

echo [OK] Executable trouve : %EXE%
echo.
echo Lancement de l'application...
echo.
start "" "%EXE%"

REM Laisse quelques secondes au programme pour demarrer,
REM puis verifie qu'il tourne toujours (detecte un echec type "code 1").
timeout /t 6 /nobreak >nul
tasklist /FI "IMAGENAME eq DhavantCroissance.exe" 2>nul | find /I "DhavantCroissance.exe" >nul
if errorlevel 1 (
    tasklist /FI "IMAGENAME eq ChurchApp.exe" 2>nul | find /I "ChurchApp.exe" >nul
)
if errorlevel 1 (
    echo [ERREUR] L'application s'est arretee immediatement.
    echo.
    echo  - Reconstruisez le .exe (build_windows.bat)
    echo  - Consultez la trace d'erreur :
    echo      %LOCALAPPDATA%\ChurchApp\error.log
    echo    ou le journal serveur :
    echo      %LOCALAPPDATA%\ChurchApp\django.log
    echo.
    pause
    exit /b 1
)

echo [OK] Application lancee !
echo.
echo   Si la fenetre ne s'affiche pas, ouvrez : http://127.0.0.1:13948
echo.
echo   Fichiers de donnees et journaux :
echo   %LOCALAPPDATA%\ChurchApp\
echo.
endlocal
exit /b 0