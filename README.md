# Chronobio - Client de jeu

Client pour le jeu Chronobio, un jeu de simulation de production de soupe bio.

## Installation

### Prérequis

- Python 3.11 ou supérieur
- pip

### Installation des dépendances

```bash
# Créer un environnement virtuel
python3.11 -m venv venv

# Activer l'environnement virtuel
# Sur Windows:
venv\Scripts\activate
# Sur Linux/Mac:
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Pour le développement (avec outils de test et qualité)
pip install -r requirements-dev.txt
```

## Utilisation

### Installation du serveur de jeu

Le client a besoin d'un serveur Chronobio pour fonctionner. Installez-le d'abord :

```bash
# Dans votre environnement virtuel activé
pip install --upgrade chronobio
```

### Lancer le jeu

Pour jouer, vous devez lancer trois composants dans l'ordre :

#### 1. Lancer le serveur de jeu

Dans un **premier terminal**, choisissez un port et lancez le serveur :

```bash
# Dans votre environnement virtuel activé
# Choisir un port (par exemple 12345)
python -m chronobio.game.server -p 12345
```

Le serveur reste actif et attend les connexions de clients.

#### 2. (Optionnel) Lancer le viewer (interface graphique)

Dans un **deuxième terminal**, lancez le viewer pour visualiser le jeu :

```bash
# Dans votre environnement virtuel activé
python -m chronobio.viewer -p 12345
```

Pour une fenêtre plus petite :
```bash
python -m chronobio.viewer -p 12345 --width 1100 --height 700
```

#### 3. Lancer votre client

Dans un **troisième terminal**, lancez votre client :

```bash
# Dans votre environnement virtuel activé
python -m chronobio_client -a localhost -p 12345
```

### Arrêter tous les programmes

Pour arrêter tous les programmes Chronobio en cours d'exécution :

```bash
# Dans votre environnement virtuel activé
python -m chronobio.killall
```

### Options du client

- `-a, --address`: Adresse IP du serveur de jeu (défaut: localhost)
- `-p, --port`: Port du serveur de jeu (requis)

## Structure du projet

```
chronobio_client/
├── chronobio_client/
│   ├── __init__.py
│   ├── client.py          # Client de connexion au serveur
│   ├── game_state.py      # Gestion de l'état du jeu
│   ├── actions.py         # Actions possibles dans le jeu
│   └── strategy.py        # Stratégie de jeu
├── tests/
│   ├── __init__.py
│   ├── test_client.py
│   ├── test_game_state.py
│   ├── test_actions.py
│   └── test_strategy.py
├── .github/
│   └── workflows/
│       └── ci.yml         # GitHub Actions
├── .pre-commit-config.yaml
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Développement

### Lancer les tests

```bash
pytest
```

### Lancer les tests avec couverture

```bash
pytest --cov=chronobio_client --cov-report=html
```

### Vérifier la qualité du code

```bash
# Linting avec ruff
ruff check .

# Vérification des types avec mypy
mypy chronobio_client
```

### Pré-commit hooks

```bash
pre-commit install
```

## Stratégie

La stratégie actuelle est basique : le client achète un champ au début, puis n'effectue plus d'actions. Cette stratégie peut être améliorée pour optimiser la production et les ventes.









