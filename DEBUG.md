# Guide de débogage - Chronobio

Si vous voyez l'interface graphique mais pas les actions de jeu, suivez ces étapes :

## Vérifications à faire

### 1. Vérifier que le client se connecte

Dans le terminal où vous avez lancé le client (`python -m chronobio_client -a localhost -p 12345`), vous devriez voir :

```
Connecté au serveur localhost:12345
Données reçues (première fois): {...}
Jour 1 - Argent: 100000€ - Champs: 0 - Ouvriers: 0
Action envoyée: 0 ACHETER_CHAMP
```

Si vous ne voyez pas ces messages, le client ne se connecte pas correctement.

### 2. Vérifier les messages d'erreur

Regardez attentivement le terminal du client. Y a-t-il des messages d'erreur en rouge ?

### 3. Vérifier que le serveur fonctionne

Dans le terminal du serveur, vous devriez voir des messages indiquant qu'un client s'est connecté.

### 4. Vérifier que le viewer affiche quelque chose

Dans l'interface graphique, vous devriez voir :
- Une ferme (ou plusieurs si plusieurs clients sont connectés)
- Des informations sur le jour, l'argent, etc.
- Des animations lorsque des actions sont effectuées

## Solutions courantes

### Le client se connecte mais ne fait rien

Si vous voyez "Connecté au serveur" mais pas d'actions :
1. Vérifiez que le client continue de recevoir des données (les messages "Jour X - Argent: ..." devraient continuer)
2. Vérifiez qu'il y a assez d'argent pour effectuer des actions
3. Regardez les logs pour voir si des actions sont générées mais pas envoyées

### Erreur "Format de données inattendu"

Cela signifie que le format JSON reçu n'est pas celui attendu. Le client affichera les clés présentes dans les données pour aider au débogage.

### Le client se bloque après quelques tours

Cela peut arriver si :
- La stratégie génère une action invalide
- Le client est bloqué par le serveur (pas assez d'argent, action invalide, etc.)
- Il y a une erreur dans le parsing des données

## Commandes utiles

Pour voir les logs détaillés, vous pouvez modifier temporairement le code pour ajouter plus de `print()` dans `client.py` ou `strategy.py`.

## Test rapide

Pour tester si le client fonctionne, essayez de lancer plusieurs clients en même temps. Ils devraient tous apparaître dans le viewer.




