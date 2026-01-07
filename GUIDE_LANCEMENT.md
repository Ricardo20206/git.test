# Guide de lancement - Chronobio

Guide étape par étape pour lancer le jeu Chronobio sur Windows.

## Prérequis

- Python 3.11 ou supérieur installé
- Terminal PowerShell ou Invite de commandes

## Installation initiale

### 1. Ouvrir un terminal

Ouvrez PowerShell ou l'Invite de commandes dans le dossier du projet (`C:\Users\mberi\Desktop\Curs`).

### 2. Créer et activer l'environnement virtuel

```powershell
# Créer l'environnement virtuel (si pas déjà fait)
python -m venv venv

# Activer l'environnement virtuel
venv\Scripts\activate
```

Vous devriez voir `(venv)` au début de votre ligne de commande.

### 3. Installer les dépendances

```powershell
# Installer le serveur de jeu Chronobio
pip install --upgrade chronobio

# (Optionnel) Installer les outils de développement
pip install -r requirements-dev.txt
```

## Lancer une partie

### Option 1 : Avec interface graphique (recommandé)

Vous aurez besoin de **3 terminaux** ouverts :

#### Terminal 1 - Serveur de jeu

```powershell
# Activer l'environnement virtuel
venv\Scripts\activate

# Lancer le serveur sur le port 12345
python -m chronobio.game.server -p 12345
```

Laissez ce terminal ouvert, le serveur doit continuer à tourner.

#### Terminal 2 - Viewer (interface graphique)

```powershell
# Activer l'environnement virtuel
venv\Scripts\activate

# Lancer le viewer
python -m chronobio.viewer -p 12345
```

Une fenêtre graphique devrait s'ouvrir pour visualiser le jeu.

#### Terminal 3 - Votre client

```powershell
# Activer l'environnement virtuel
venv\Scripts\activate

# Lancer votre client
python -m chronobio_client -a localhost -p 12345
```

Votre client se connectera au serveur et commencera à jouer automatiquement !

### Option 2 : Sans interface graphique (mode texte uniquement)

Vous aurez besoin de **2 terminaux** :

#### Terminal 1 - Serveur de jeu

```powershell
venv\Scripts\activate
python -m chronobio.game.server -p 12345
```

#### Terminal 2 - Votre client

```powershell
venv\Scripts\activate
python -m chronobio_client -a localhost -p 12345
```

## Arrêter le jeu

Pour arrêter tous les programmes Chronobio :

```powershell
venv\Scripts\activate
python -m chronobio.killall
```

Ou fermez simplement les terminaux (Ctrl+C dans chaque terminal).

## Dépannage

### Erreur "Port already in use"

Le port 12345 est déjà utilisé. Choisissez un autre port :

```powershell
# Serveur
python -m chronobio.game.server -p 12346

# Viewer (si utilisé)
python -m chronobio.viewer -p 12346

# Client
python -m chronobio_client -a localhost -p 12346
```

### Erreur "Module not found"

Vérifiez que :
1. L'environnement virtuel est activé (`(venv)` visible)
2. Le package chronobio est installé : `pip install --upgrade chronobio`
3. Vous êtes dans le bon répertoire

### Le client ne se connecte pas

Vérifiez que :
1. Le serveur est bien lancé et fonctionne
2. Le port utilisé est le même partout
3. L'adresse est `localhost` (ou `127.0.0.1`)

## Commandes rapides (résumé)

```powershell
# Terminal 1 - Serveur
venv\Scripts\activate
python -m chronobio.game.server -p 12345

# Terminal 2 - Viewer (optionnel)
venv\Scripts\activate
python -m chronobio.viewer -p 12345

# Terminal 3 - Client
venv\Scripts\activate
python -m chronobio_client -a localhost -p 12345
```


