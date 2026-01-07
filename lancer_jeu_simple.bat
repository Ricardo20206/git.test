@echo off
REM Script simple pour lancer le jeu avec 2 clients
REM Usage: lancer_jeu_simple.bat [port]

set PORT=12345
if not "%1"=="" set PORT=%1

echo Lancement du jeu Chronobio sur le port %PORT%
echo.

REM Obtenir le répertoire courant
set CURRENT_DIR=%~dp0
cd /d "%CURRENT_DIR%"

REM Lancer le serveur dans un nouveau terminal
start "Chronobio - Serveur" cmd /k "cd /d %CURRENT_DIR% && venv\Scripts\activate.bat && python -m chronobio.game.server -p %PORT%"

timeout /t 3 /nobreak >nul 2>&1

REM Lancer le viewer dans un nouveau terminal
start "Chronobio - Viewer" cmd /k "cd /d %CURRENT_DIR% && venv\Scripts\activate.bat && python -m chronobio.viewer -p %PORT%"

timeout /t 2 /nobreak >nul 2>&1

REM Lancer 2 clients dans de nouveaux terminaux
start "Chronobio - Client 1" cmd /k "cd /d %CURRENT_DIR% && venv\Scripts\activate.bat && python -m chronobio_client -a localhost -p %PORT% -n Client1"
timeout /t 1 /nobreak >nul 2>&1

start "Chronobio - Client 2" cmd /k "cd /d %CURRENT_DIR% && venv\Scripts\activate.bat && python -m chronobio_client -a localhost -p %PORT% -n Client2"

echo.
echo Tous les composants sont lances!
echo.
echo Fenetres ouvertes:
echo    1. Serveur de jeu
echo    2. Viewer (interface graphique)
echo    3. Client 1
echo    4. Client 2
echo.
echo Pour arreter, fermez toutes les fenetres ou utilisez Ctrl+C
echo.
