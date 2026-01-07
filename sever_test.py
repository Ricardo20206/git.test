import socket
import json

HOST = "localhost"
PORT = 12345

game_state = {
    "farms": [
        {
            "money": 1000,
            "day": 1,
            "fields": [],
            "workers": []
        }
    ]
}

def send_state(conn):
    msg = json.dumps(game_state) + "\n"
    conn.sendall(msg.encode("utf-8"))

def handle_client(conn, addr):
    print("Client connecté :", addr)

    while True:
        # 1️⃣ envoyer l'état
        send_state(conn)
        print("État envoyé")

        # 2️⃣ recevoir l'action
        data = conn.recv(1024)
        if not data:
            print("Client déconnecté")
            break

        action = data.decode("utf-8").strip()
        print("Action reçue :", repr(action))

        # 3️⃣ logique de jeu minimale
        game_state["farms"][0]["day"] += 1

    conn.close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)
    print("Serveur Chronobio prêt")

    while True:
        conn, addr = server.accept()
        handle_client(conn, addr)

if __name__ == "__main__":
    main()
