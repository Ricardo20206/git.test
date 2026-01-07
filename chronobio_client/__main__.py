"""Point d'entrée principal du client Chronobio."""

import argparse
import sys
from chronobio_client.client import ChronobioClient


def main() -> None:
    """Fonction principale pour lancer le client."""
    parser = argparse.ArgumentParser(
        description="Client pour le jeu Chronobio"
    )
    parser.add_argument(
        "-a",
        "--address",
        type=str,
        default="localhost",
        help="Adresse IP du serveur de jeu (défaut: localhost)",
    )
    parser.add_argument(
        "-p",
        "--port",
        type=int,
        required=True,
        help="Port du serveur de jeu",
    )
    parser.add_argument(
        "-n",
        "--name",
        type=str,
        default="client",
        help="Nom du client (défaut: client)",
    )

    args = parser.parse_args()

    try:
        client = ChronobioClient(args.address, args.port, args.name)
        client.run()
    except KeyboardInterrupt:
        print("\nArrêt du client...")
        sys.exit(0)
    except ConnectionError:
        # L'erreur a déjà été affichée dans client.run()
        sys.exit(1)
    except Exception as e:
        print(f"Erreur inattendue: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()












