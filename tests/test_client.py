"""Tests pour le client."""

import json
import socket
from unittest.mock import MagicMock, patch

import pytest
from chronobio_client.client import ChronobioClient
from chronobio_client.game_state import GameState


class TestChronobioClient:
    """Tests pour la classe ChronobioClient."""

    def test_client_initialization(self) -> None:
        """Test d'initialisation du client."""
        client = ChronobioClient("localhost", 12345)
        assert client.address == "localhost"
        assert client.port == 12345
        assert client.socket is None

    @patch("socket.socket")
    def test_connect(self, mock_socket_class: MagicMock) -> None:
        """Test de connexion au serveur."""
        mock_socket = MagicMock()
        mock_socket_class.return_value = mock_socket

        client = ChronobioClient("localhost", 12345)
        client.connect()

        mock_socket_class.assert_called_once_with(
            socket.AF_INET, socket.SOCK_STREAM
        )
        mock_socket.connect.assert_called_once_with(("localhost", 12345))
        assert client.socket == mock_socket

    @patch("socket.socket")
    def test_connect_error(self, mock_socket_class: MagicMock) -> None:
        """Test de gestion d'erreur de connexion."""
        mock_socket = MagicMock()
        mock_socket.connect.side_effect = Exception("Connection failed")
        mock_socket_class.return_value = mock_socket

        client = ChronobioClient("localhost", 12345)
        with pytest.raises(ConnectionError):
            client.connect()

    def test_receive_data(self) -> None:
        """Test de réception de données."""
        client = ChronobioClient("localhost", 12345)
        mock_socket = MagicMock()
        client.socket = mock_socket

        test_data = {"day": 1, "money": 100000}
        json_data = json.dumps(test_data).encode("utf-8")
        mock_socket.recv.return_value = json_data

        result = client.receive_data()
        assert result == test_data

    def test_receive_data_not_connected(self) -> None:
        """Test de réception de données sans connexion."""
        client = ChronobioClient("localhost", 12345)
        with pytest.raises(RuntimeError, match="Socket non connecté"):
            client.receive_data()

    def test_send_actions(self) -> None:
        """Test d'envoi d'actions."""
        client = ChronobioClient("localhost", 12345)
        mock_socket = MagicMock()
        client.socket = mock_socket

        actions = ["0 ACHETER_CHAMP", "1 SEMER PATATE 1"]
        client.send_actions(actions)

        assert mock_socket.sendall.call_count == 3  # 2 actions + ligne vide
        calls = mock_socket.sendall.call_args_list
        assert calls[0][0][0] == b"0 ACHETER_CHAMP\n"
        assert calls[1][0][0] == b"1 SEMER PATATE 1\n"
        assert calls[2][0][0] == b"\n"

    def test_send_actions_not_connected(self) -> None:
        """Test d'envoi d'actions sans connexion."""
        client = ChronobioClient("localhost", 12345)
        with pytest.raises(RuntimeError, match="Socket non connecté"):
            client.send_actions(["0 ACHETER_CHAMP"])












