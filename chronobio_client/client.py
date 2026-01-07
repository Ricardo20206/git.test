"""Client de connexion au serveur Chronobio."""

import json
import socket
import sys
from typing import Any, Dict, List, Optional

from chronobio_client.game_state import GameState
from chronobio_client.strategy import Strategy


class ChronobioClient:
    """Client pour se connecter au serveur Chronobio."""

    def __init__(self, address: str, port: int, name: str = "client") -> None:
        """Initialise le client."""
        self.address = address
        self.port = port
        self.name = name
        self.socket: Optional[socket.socket] = None
        self.strategy = Strategy()

    def connect(self) -> None:
        """Établit la connexion au serveur et s'enregistre comme joueur."""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(10.0)  # Timeout de 10 secondes pour la réception (augmenté)
            self.socket.connect((self.address, self.port))
            print(f"✓ Connecté au serveur {self.address}:{self.port}")
            
            # Le serveur attend d'abord le statut (0 = joueur, 1 = spectateur)
            print("📝 Enregistrement en tant que joueur...")
            self.socket.sendall(b"0\n")  # 0 = joueur (pas spectateur)
            
            # Ensuite le serveur attend le nom
            self.socket.sendall(f"{self.name}\n".encode("utf-8"))
            print(f"✓ Enregistré avec le nom: {self.name}")
            print("⏳ Attente des données du serveur...")
        except Exception as e:
            raise ConnectionError(
                f"Impossible de se connecter au serveur: {e}"
            ) from e

    def receive_data(self) -> Dict[str, Any]:
        """Reçoit les données JSON du serveur (une ligne JSON à la fois)."""
        if not self.socket:
            raise RuntimeError("Socket non connecté")

        buffer = b""
        max_iterations = 1000  # Limite de sécurité
        iteration = 0
        
        while iteration < max_iterations:
            iteration += 1
            try:
                chunk = self.socket.recv(4096)
                if not chunk:
                    raise ConnectionError("Connexion fermée par le serveur")
                buffer += chunk
                print(f"📥 Données reçues: {len(chunk)} bytes (total: {len(buffer)} bytes)")
            except socket.timeout:
                timeout_duration = self.socket.gettimeout() or 10.0
                print(f"⏰ Timeout - Le serveur n'a pas envoyé de données après {int(timeout_duration)} secondes")
                print("💡 Conseils:")
                print("   - Vérifiez que le serveur est bien lancé: python -m chronobio.game.server -p 12345")
                print("   - Le serveur Chronobio attend souvent plusieurs clients avant de continuer")
                print("   - Essayez de lancer plusieurs clients en même temps (dans des terminaux séparés)")
                print("   - Vérifiez les logs du serveur pour voir s'il détecte votre connexion")
                raise ConnectionError("Timeout: aucune donnée reçue du serveur")
            
            # Décoder en UTF-8
            try:
                decoded = buffer.decode("utf-8")
            except UnicodeDecodeError:
                # Continuer à recevoir pour obtenir des bytes complets
                continue
            
            # Chercher une ligne complète (terminée par \n)
            if "\n" in decoded:
                lines = decoded.split("\n", 1)
                line = lines[0].strip()
                
                if line:  # Si la ligne n'est pas vide
                    # Ignorer les messages de confirmation du serveur (comme "OK")
                    if line.upper() in ("OK", "OKAY", "READY"):
                        print(f"✓ Message du serveur: {line}")
                        # Continuer à recevoir les données
                        buffer = lines[1].encode("utf-8") if len(lines) > 1 else b""
                        continue
                    
                    try:
                        print(f"📄 Ligne JSON reçue ({len(line)} caractères)")
                        data = json.loads(line)
                        print(f"✓ JSON parsé avec succès")
                        return data
                    except json.JSONDecodeError as e:
                        print(f"❌ Erreur de parsing JSON: {e}")
                        print(f"   Ligne reçue: {line[:200]}")
                        raise
                else:
                    # Ligne vide, continuer
                    buffer = lines[1].encode("utf-8") if len(lines) > 1 else b""
                    continue
            
            # Si le buffer devient trop gros, il y a un problème
            if len(buffer) > 100000:
                raise ValueError("Données JSON trop volumineuses ou invalides")
        
        raise ValueError("Trop d'itérations dans receive_data")

    def send_actions(self, actions: List[str]) -> None:
        """Envoie les actions au serveur."""
        if not self.socket:
            raise RuntimeError("Socket non connecté")

        for action in actions:
            message = action + "\n"
            self.socket.sendall(message.encode("utf-8"))
            print(f"Action envoyée: {action}")

        # Envoyer une ligne vide pour terminer
        self.socket.sendall(b"\n")

    def run(self) -> None:
        """Boucle principale du client."""
        self.connect()

        try:
            while True:
                # Recevoir l'état du jeu
                data = self.receive_data()
                
                # Restaurer le timeout normal après avoir reçu les données
                if hasattr(self, '_old_timeout'):
                    self.socket.settimeout(self._old_timeout)
                    delattr(self, '_old_timeout')

                # Afficher les données reçues pour débogage (premier tour seulement)
                if not hasattr(self, "_first_turn"):
                    print(f"\n=== PREMIER TOUR ===")
                    print(f"Données reçues: {json.dumps(data, indent=2)[:800]}...")
                    print(f"Clés dans les données: {list(data.keys())}")
                    self._first_turn = True

                # Extraire les informations de notre ferme
                # Le serveur envoie un dictionnaire avec une clé "farms" contenant une liste
                if "farms" in data and isinstance(data["farms"], list) and len(data["farms"]) > 0:
                    # Prendre la première ferme (notre ferme)
                    farm_data = data["farms"][0]
                    print(f"✓ Ferme trouvée dans 'farms' (ferme #{0})")
                elif "day" in data or "money" in data:
                    # Les données sont directement notre ferme
                    farm_data = data
                    print(f"✓ Données directement de la ferme")
                else:
                    print(f"⚠ Format de données inattendu: {list(data.keys())}")
                    farm_data = {}

                game_state = GameState(farm_data)

                # Afficher l'état actuel
                print(f"\n{'='*60}")
                print(f"📊 TOUR {game_state.day}")
                print(f"{'='*60}")
                print(f"💰 Argent: {game_state.money:,}€")
                print(f"🌾 Champs: {len(game_state.fields)}")
                print(f"👷 Ouvriers: {len(game_state.workers)}")
                print(f"🚜 Tracteurs: {len(game_state.tractors)}")
                
                # Afficher les champs avec leur état
                if game_state.fields:
                    print(f"\n📋 État des champs:")
                    for field in game_state.fields:
                        status = "Vide"
                        if field.vegetable:
                            status = f"{field.vegetable}"
                            if field.harvestable:
                                status += " (Récoltable!)"
                            elif field.water_needed > 0:
                                status += f" (Besoin d'eau: {field.water_needed})"
                        print(f"   Champ {field.number}: {status}")
                
                # Afficher le stock de l'usine
                if game_state.soup_factory_stock:
                    total_stock = sum(game_state.soup_factory_stock.values())
                    if total_stock > 0:
                        print(f"\n🏭 Stock usine: {total_stock} légumes")
                        for veg, qty in game_state.soup_factory_stock.items():
                            if qty > 0:
                                print(f"   - {veg}: {qty}")

                # Vérifier si on est bloqué
                if game_state.blocked:
                    print("\n⚠️  FERME BLOQUÉE - Arrêt du client")
                    print(f"   Jour: {game_state.day}")
                    print(f"   Argent: {game_state.money}€")
                    print(f"   Champs: {len(game_state.fields)}")
                    print(f"   Ouvriers: {len(game_state.workers)}")
                    print(f"   Tracteurs: {len(game_state.tractors)}")
                    print("\n💡 La ferme peut être bloquée si:")
                    print("   - Les actions envoyées étaient invalides")
                    print("   - Pas assez d'argent pour payer les salaires")
                    print("   - Actions conflictuelles (même ouvrier utilisé plusieurs fois)")
                    break

                # Générer les actions avec la stratégie
                actions = self.strategy.get_actions(game_state)
                print(f"\n🎯 Actions générées: {len(actions)} action(s)")
                if actions:
                    for i, action in enumerate(actions, 1):
                        print(f"   {i}. {action}")

                # Envoyer les actions
                if actions:
                    print(f"\n📤 Envoi des actions au serveur...")
                    self.send_actions(actions)
                    print(f"✅ Actions envoyées avec succès")
                else:
                    # Envoyer une ligne vide si aucune action
                    print(f"\n⏭  Aucune action à envoyer, envoi d'une ligne vide")
                    self.socket.sendall(b"\n")
                
                # Attendre la réponse du serveur pour le prochain tour
                # Le serveur peut prendre du temps s'il attend d'autres clients
                print("⏳ Attente de la réponse du serveur (le serveur peut attendre d'autres clients)...")
                # Augmenter temporairement le timeout pour attendre la réponse
                # (le timeout sera restauré après la réception des données)
                if not hasattr(self, '_old_timeout'):
                    self._old_timeout = self.socket.gettimeout()
                self.socket.settimeout(30.0)  # 30 secondes pour permettre au serveur d'attendre d'autres clients

        except KeyboardInterrupt:
            print("\nArrêt du client...")
        except ConnectionError as e:
            # Ne pas afficher deux fois les erreurs de connexion
            print(f"\n❌ {e}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"\n❌ Erreur: {e}", file=sys.stderr)
            import traceback
            traceback.print_exc()
            raise
        finally:
            if self.socket:
                self.socket.close()

