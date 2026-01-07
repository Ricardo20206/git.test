"""Tests pour la stratégie."""

import pytest
from chronobio_client.strategy import Strategy
from chronobio_client.game_state import GameState, Field


class TestStrategy:
    """Tests pour la classe Strategy."""

    def test_strategy_initialization(self) -> None:
        """Test d'initialisation de la stratégie."""
        strategy = Strategy()
        assert strategy.vegetable_rotation == 0

    def test_strategy_buy_field(self) -> None:
        """Test d'achat de champ avec la stratégie."""
        strategy = Strategy()
        data = {
            "day": 1,
            "money": 50000,
            "blocked": False,
            "fields": [],
            "tractors": [],
            "workers": [],
            "soup_factory_stock": {},
            "soup_factory_shutdown": 0,
            "loans": [],
        }
        game_state = GameState(data)

        actions = strategy.get_actions(game_state)
        assert len(actions) >= 1
        assert any("ACHETER_CHAMP" in action for action in actions)

    def test_strategy_employ_worker(self) -> None:
        """Test d'embauche d'ouvrier."""
        strategy = Strategy()
        data = {
            "day": 1,
            "money": 50000,
            "blocked": False,
            "fields": [{"number": 1}],
            "tractors": [],
            "workers": [],
            "soup_factory_stock": {},
            "soup_factory_shutdown": 0,
            "loans": [],
        }
        game_state = GameState(data)

        actions = strategy.get_actions(game_state)
        assert any("EMPLOYER" in action for action in actions)

    def test_strategy_sow_field(self) -> None:
        """Test de semis sur un champ."""
        strategy = Strategy()
        data = {
            "day": 1,
            "money": 50000,
            "blocked": False,
            "fields": [{"number": 1, "vegetable": None}],
            "tractors": [],
            "workers": [{"number": 1, "location": 0, "tractor": None, "salary": 1000}],
            "soup_factory_stock": {},
            "soup_factory_shutdown": 0,
            "loans": [],
        }
        game_state = GameState(data)

        actions = strategy.get_actions(game_state)
        assert any("SEMER" in action for action in actions)

    def test_strategy_water_field(self) -> None:
        """Test d'arrosage d'un champ."""
        strategy = Strategy()
        data = {
            "day": 1,
            "money": 50000,
            "blocked": False,
            "fields": [
                {
                    "number": 1,
                    "vegetable": "PATATE",
                    "water_needed": 5,
                    "watered": 0,
                }
            ],
            "tractors": [],
            "workers": [{"number": 1, "location": 0, "tractor": None, "salary": 1000}],
            "soup_factory_stock": {},
            "soup_factory_shutdown": 0,
            "loans": [],
        }
        game_state = GameState(data)

        actions = strategy.get_actions(game_state)
        assert any("ARROSER" in action for action in actions)

    def test_strategy_cook_soup(self) -> None:
        """Test de cuisson de soupe."""
        strategy = Strategy()
        data = {
            "day": 1,
            "money": 50000,
            "blocked": False,
            "fields": [],
            "tractors": [],
            "workers": [{"number": 1, "location": 0, "tractor": None, "salary": 1000}],
            "soup_factory_stock": {"PATATE": 2000, "POIREAU": 2000},
            "soup_factory_shutdown": 0,
            "loans": [],
        }
        game_state = GameState(data)

        actions = strategy.get_actions(game_state)
        assert any("CUISINER" in action for action in actions)

    def test_strategy_no_cook_when_shutdown(self) -> None:
        """Test qu'on ne cuisine pas quand l'usine est arrêtée."""
        strategy = Strategy()
        data = {
            "day": 1,
            "money": 50000,
            "blocked": False,
            "fields": [],
            "tractors": [],
            "workers": [{"number": 1, "location": 0, "tractor": None, "salary": 1000}],
            "soup_factory_stock": {"PATATE": 2000},
            "soup_factory_shutdown": 10,
            "loans": [],
        }
        game_state = GameState(data)

        actions = strategy.get_actions(game_state)
        assert not any("CUISINER" in action for action in actions)

    def test_strategy_no_action_if_no_money(self) -> None:
        """Test qu'aucune action coûteuse n'est effectuée sans argent."""
        strategy = Strategy()
        data = {
            "day": 1,
            "money": 1000,  # Pas assez pour acheter quoi que ce soit
            "blocked": False,
            "fields": [],
            "tractors": [],
            "workers": [],
            "soup_factory_stock": {},
            "soup_factory_shutdown": 0,
            "loans": [],
        }
        game_state = GameState(data)

        actions = strategy.get_actions(game_state)
        # Ne devrait pas avoir d'actions coûteuses
        assert not any("ACHETER_CHAMP" in action for action in actions)
        assert not any("EMPLOYER" in action for action in actions)
