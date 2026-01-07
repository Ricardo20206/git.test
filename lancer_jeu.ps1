# Script pour lancer le jeu Chronobio avec plusieurs clients
# Usage: .\lancer_jeu.ps1 [port] [nombre_de_clients]

param(
    [int]$Port = 12345,
    [int]$NombreClients = 2
)

Write-Host "🎮 Lancement du jeu Chronobio" -ForegroundColor Green
Write-Host "Port: $Port" -ForegroundColor Cyan
Write-Host "Nombre de clients: $NombreClients" -ForegroundColor Cyan
Write-Host ""

# Vérifier que l'environnement virtuel existe
if (-not (Test-Path "venv\Scripts\activate.ps1")) {
    Write-Host "❌ Erreur: L'environnement virtuel n'existe pas!" -ForegroundColor Red
    Write-Host "   Créez-le avec: python -m venv venv" -ForegroundColor Yellow
    exit 1
}

# Obtenir le répertoire courant
$currentDir = (Get-Location).Path

# Vérifier que chronobio est installé
Write-Host "🔍 Vérification des dépendances..." -ForegroundColor Yellow
$chronobioInstalled = python -c "import chronobio" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "⚠️  Installation de chronobio..." -ForegroundColor Yellow
    pip install --upgrade chronobio
}

Write-Host ""
Write-Host "🚀 Démarrage du serveur sur le port $Port..." -ForegroundColor Green
Write-Host "   (Ouvrez un nouveau terminal pour voir les logs du serveur)" -ForegroundColor Gray
Write-Host ""

# Lancer le serveur en arrière-plan
$serverCommand = "cd `"$currentDir`"; venv\Scripts\activate.ps1; python -m chronobio.game.server -p $Port"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $serverCommand -WindowStyle Normal

# Attendre un peu que le serveur démarre
Start-Sleep -Seconds 3

Write-Host "👁️  Démarrage du viewer (interface graphique)..." -ForegroundColor Green
# Lancer le viewer en arrière-plan
$viewerCommand = "cd `"$currentDir`"; venv\Scripts\activate.ps1; python -m chronobio.viewer -p $Port"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $viewerCommand -WindowStyle Normal

# Attendre un peu que le viewer démarre
Start-Sleep -Seconds 2

Write-Host ""
Write-Host "🎯 Lancement de $NombreClients client(s)..." -ForegroundColor Green
Write-Host ""

# Lancer plusieurs clients
for ($i = 1; $i -le $NombreClients; $i++) {
    $clientName = "Client$i"
    Write-Host "   → Lancement de $clientName..." -ForegroundColor Cyan
    
    $clientCommand = "cd `"$currentDir`"; venv\Scripts\activate.ps1; python -m chronobio_client -a localhost -p $Port -n $clientName"
    Start-Process powershell -ArgumentList "-NoExit", "-Command", $clientCommand -WindowStyle Normal
    
    # Petit délai entre chaque client
    Start-Sleep -Seconds 1
}

Write-Host ""
Write-Host "✅ Tous les composants sont lancés!" -ForegroundColor Green
Write-Host ""
Write-Host "📋 Fenêtres ouvertes:" -ForegroundColor Yellow
Write-Host "   1. Serveur de jeu" -ForegroundColor Gray
Write-Host "   2. Viewer (interface graphique)" -ForegroundColor Gray
for ($i = 1; $i -le $NombreClients; $i++) {
    Write-Host "   $($i+2). Client $i" -ForegroundColor Gray
}
Write-Host ""
Write-Host "Pour arrêter le jeu, fermez toutes les fenêtres ou utilisez Ctrl+C dans chaque terminal" -ForegroundColor Yellow
Write-Host "Ou utilisez: python -m chronobio.killall" -ForegroundColor Yellow
Write-Host ""
