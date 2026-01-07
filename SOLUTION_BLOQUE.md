# Problème : Client bloqué après connexion

## Symptôme
Vous voyez seulement `Connecté au serveur localhost:12345` et rien d'autre.

## Cause probable
Le client se connecte mais reste bloqué en attendant des données que le serveur n'envoie pas immédiatement.

## Solutions à essayer

### Solution 1 : Vérifier que le serveur fonctionne
Dans le terminal du serveur, vous devriez voir des messages indiquant qu'un client s'est connecté. Si vous ne voyez rien, le serveur ne détecte peut-être pas la connexion.

### Solution 2 : Utiliser le script de test
Testez la connexion avec le script de test :
```powershell
python test_connection.py 12345
```

Cela vous dira si le serveur envoie bien des données.

### Solution 3 : Vérifier le protocole du serveur
Il est possible que le serveur Chronobio envoie les données dans un format différent. 

**Selon la documentation Chronobio**, le serveur envoie un JSON au début de chaque tour. Le format devrait être :
```json
{
  "farms": [
    {
      "day": 1,
      "money": 100000,
      "fields": [],
      ...
    }
  ]
}
```

### Solution 4 : Redémarrer avec le nouveau code
J'ai ajouté un timeout et plus de logging. Redémarrez le client :

1. Arrêtez le client (Ctrl+C)
2. Relancez-le :
   ```powershell
   python -m chronobio_client -a localhost -p 12345
   ```

Maintenant vous devriez voir :
- `⏳ Attente des données du serveur...`
- `📥 Données reçues: X bytes`
- Ou un message de timeout après 5 secondes

### Solution 5 : Vérifier avec plusieurs clients
Essayez de lancer plusieurs clients en même temps. Si plusieurs clients se connectent mais aucun ne reçoit de données, c'est probablement un problème avec le serveur.

## Messages à chercher

Avec le nouveau code, vous devriez voir l'un de ces messages :

✅ **Bon signe** :
- `📥 Données reçues: X bytes`
- `📄 Ligne JSON reçue`
- `✓ JSON parsé avec succès`

❌ **Problème** :
- `⏰ Timeout - Le serveur n'a pas envoyé de données`
- `❌ Erreur de parsing JSON`

## Prochaines étapes

1. Redémarrez le client avec le nouveau code
2. Notez exactement ce que vous voyez dans le terminal
3. Si vous voyez un timeout, vérifiez les logs du serveur
4. Partagez les messages d'erreur si vous en voyez




