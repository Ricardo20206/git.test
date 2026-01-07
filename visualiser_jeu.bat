@echo off
REM Script pour visualiser le jeu Chronobio avec l'interface graphique
REM Usage: visualiser_jeu.bat [port]

set PORT=12345
if not "%1"=="" set PORT=%1

echo ========================================
echo   VISUALISATION DU JEU CHRONOBIO
echo ========================================
echo Port: %PORT%
echo.
echo Ce script va lancer:
echo   1. Le serveur de jeu
echo   2. Le viewer (interface graphique)
echo   3. 2 clients automatiques
echo.
echo Appuyez sur une touche pour continuer...
pause >nul

REM Obtenir le répertoire courant
set CURRENT_DIR=%~dp0
cd /d "%CURRENT_DIR%"

echo.
echo [1/4] Lancement du serveur...
start "Chronobio - Serveur" cmd /k "cd /d %CURRENT_DIR% && venv\Scripts\activate.bat && python -m chronobio.game.server -p %PORT%"

timeout /t 3 /nobreak >nul 2>&1

echo [2/4] Lancement du viewer (interface graphique)...
start "Chronobio - Viewer" cmd /k "cd /d %CURRENT_DIR% && venv\Scripts\activate.bat && python -m chronobio.viewer -p %PORT%"

timeout /t 3 /nobreak >nul 2>&1

echo [3/4] Lancement du Client 1...
start "Chronobio - Client 1" cmd /k "cd /d %CURRENT_DIR% && venv\Scripts\activate.bat && python -m chronobio_client -a localhost -p %PORT% -n Client1"

timeout /t 2 /nobreak >nul 2>&1

echo [4/4] Lancement du Client 2...
start "Chronobio - Client 2" cmd /k "cd /d %CURRENT_DIR% && venv\Scripts\activate.bat && python -m chronobio_client -a localhost -p %PORT% -n Client2"

echo.
echo ========================================
echo   TOUS LES COMPOSANTS SONT LANCES!
echo ========================================
echo.
echo Fenetres ouvertes:
echo   - Serveur: Gere la partie
echo   - Viewer: Interface graphique (fenetre principale)
echo   - Client 1: Joueur automatique
echo   - Client 2: Joueur automatique
echo.
echo L'interface graphique devrait s'ouvrir dans quelques secondes.
echo Vous verrez les fermes evoluer en temps reel!
echo.
echo Pour arreter: Fermez toutes les fenetres ou utilisez Ctrl+C
echo.


