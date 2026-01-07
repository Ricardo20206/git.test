"""Tests pour les actions."""

import pytest
from chronobio_client.actions import Actions


class TestActions:
    """Tests pour la classe Actions."""

    def test_buy_field(self) -> None:
        """Test de l'achat d'un champ."""
        assert Actions.buy_field() == "0 ACHETER_CHAMP"
        assert Actions.buy_field(0) == "0 ACHETER_CHAMP"

    def test_sow(self) -> None:
        """Test du semis."""
        assert Actions.sow(1, "PATATE", 1) == "1 SEMER PATATE 1"
        assert Actions.sow(2, "POIREAU", 3) == "2 SEMER POIREAU 3"

    def test_water(self) -> None:
        """Test de l'arrosage."""
        assert Actions.water(1, 1) == "1 ARROSER 1"
        assert Actions.water(2, 3) == "2 ARROSER 3"

    def test_sell(self) -> None:
        """Test de la vente."""
        assert Actions.sell(0, 1) == "0 VENDRE 1"
        assert Actions.sell(0, 3) == "0 VENDRE 3"

    def test_buy_tractor(self) -> None:
        """Test de l'achat d'un tracteur."""
        assert Actions.buy_tractor() == "0 ACHETER_TRACTEUR"
        assert Actions.buy_tractor(0) == "0 ACHETER_TRACTEUR"

    def test_store(self) -> None:
        """Test du stockage."""
        assert Actions.store(1, 1, 1) == "1 STOCKER 1 1"
        assert Actions.store(2, 3, 2) == "2 STOCKER 3 2"

    def test_cook(self) -> None:
        """Test de la cuisine."""
        assert Actions.cook(1) == "1 CUISINER"
        assert Actions.cook(2) == "2 CUISINER"

    def test_employ(self) -> None:
        """Test de l'embauche."""
        assert Actions.employ() == "0 EMPLOYER"
        assert Actions.employ(0) == "0 EMPLOYER"

    def test_fire(self) -> None:
        """Test du licenciement."""
        assert Actions.fire(0, 1) == "0 LICENCIER 1"
        assert Actions.fire(0, 2) == "0 LICENCIER 2"

    def test_borrow(self) -> None:
        """Test de l'emprunt."""
        assert Actions.borrow(0, 10000) == "0 EMPRUNTER 10000"
        assert Actions.borrow(0, 50000) == "0 EMPRUNTER 50000"












