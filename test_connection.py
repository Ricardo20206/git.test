"""Script de test simple pour vérifier la connexion au serveur."""

import socket
import json
import sys

def test_connection(address: str, port: int) -> None:
    """Teste la connexion au serveur."""
    try:
        print(f"Tentative de connexion à {address}:{port}...")
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((address, port))
        print("✓ Connexion réussie!")
        
        # Recevoir les premières données
        print("Réception des données...")
        buffer = b""
        sock.settimeout(2.0)  # Timeout de 2 secondes
        
        try:
            while True:
                chunk = sock.recv(4096)
                if not chunk:
                    break
                buffer += chunk
                try:
                    decoded = buffer.decode("utf-8")
                    if "\n" in decoded:
                        line = decoded.split("\n")[0].strip()
                        if line:
                            data = json.loads(line)
                            print(f"✓ Données reçues:")
                            print(f"  Clés: {list(data.keys())}")
                            if "farms" in data:
                                print(f"  Nombre de fermes: {len(data['farms'])}")
                                if data["farms"]:
                                    farm = data["farms"][0]
                                    print(f"  Première ferme - Clés: {list(farm.keys())}")
                                    print(f"    Argent: {farm.get('money', 'N/A')}")
                                    print(f"    Jour: {farm.get('day', 'N/A')}")
                            break
                except json.JSONDecodeError:
                    continue
        except socket.timeout:
            print("⚠ Timeout - pas de données reçues")
        
        # Envoyer une action de test
        print("\nEnvoi d'une action de test...")
        test_action = "0 ACHETER_CHAMP\n\n"
        sock.sendall(test_action.encode("utf-8"))
        print("✓ Action envoyée")
        
        sock.close()
        print("\n✓ Test terminé avec succès!")
        
    except ConnectionRefusedError:
        print(f"✗ Erreur: Impossible de se connecter au serveur {address}:{port}")
        print("  Vérifiez que le serveur est lancé sur ce port.")
    except Exception as e:
        print(f"✗ Erreur: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    address = "localhost"
    port = 12345
    
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    
    test_connection(address, port)




