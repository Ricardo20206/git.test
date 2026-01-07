"""Tests pour l'état du jeu."""

import pytest
from chronobio_client.game_state import Field, Tractor, Worker, GameState


class TestField:
    """Tests pour la classe Field."""

    def test_field_creation(self) -> None:
        """Test de création d'un champ."""
        data = {
            "number": 1,
            "vegetable": "PATATE",
            "water_needed": 5,
            "watered": 3,
            "harvestable": False,
            "harvest_in_progress": False,
            "days_until_harvest": 0,
        }
        field = Field(data)
        assert field.number == 1
        assert field.vegetable == "PATATE"
        assert field.water_needed == 5
        assert field.watered == 3
        assert not field.harvestable

    def test_needs_watering(self) -> None:
        """Test de la vérification d'arrosage nécessaire."""
        field1 = Field({"water_needed": 5, "watered": 3})
        assert field1.needs_watering()

        field2 = Field({"water_needed": 0, "watered": 10})
        assert not field2.needs_watering()

    def test_is_ready_to_harvest(self) -> None:
        """Test de la vérification de récolte prête."""
        field1 = Field({"harvestable": True, "harvest_in_progress": False})
        assert field1.is_ready_to_harvest()

        field2 = Field({"harvestable": True, "harvest_in_progress": True})
        assert not field2.is_ready_to_harvest()

        field3 = Field({"harvestable": False, "harvest_in_progress": False})
        assert not field3.is_ready_to_harvest()


class TestTractor:
    """Tests pour la classe Tractor."""

    def test_tractor_creation(self) -> None:
        """Test de création d'un tracteur."""
        data = {"number": 1, "location": 2, "worker": None}
        tractor = Tractor(data)
        assert tractor.number == 1
        assert tractor.location == 2
        assert tractor.worker is None


class TestWorker:
    """Tests pour la classe Worker."""

    def test_worker_creation(self) -> None:
        """Test de création d'un ouvrier."""
        data = {"number": 1, "location": 0, "tractor": None, "salary": 1000}
        worker = Worker(data)
        assert worker.number == 1
        assert worker.location == 0
        assert worker.tractor is None
        assert worker.salary == 1000


class TestGameState:
    """Tests pour la classe GameState."""

    def test_game_state_creation(self) -> None:
        """Test de création de l'état du jeu."""
        data = {
            "day": 1,
            "money": 100000,
            "blocked": False,
            "fields": [],
            "tractors": [],
            "workers": [],
            "soup_factory_stock": {},
            "soup_factory_shutdown": 0,
            "loans": [],
        }
        state = GameState(data)
        assert state.day == 1
        assert state.money == 100000
        assert not state.blocked

    def test_get_available_fields(self) -> None:
        """Test de récupération des champs disponibles."""
        data = {
            "fields": [{"number": 1}, {"number": 3}],
            "tractors": [],
            "workers": [],
        }
        state = GameState(data)
        available = state.get_available_fields()
        assert set(available) == {2, 4, 5}

    def test_get_next_field_to_buy(self) -> None:
        """Test de récupération du prochain champ à acheter."""
        data = {
            "fields": [],
            "tractors": [],
            "workers": [],
        }
        state = GameState(data)
        assert state.get_next_field_to_buy() == 1

        data = {
            "fields": [{"number": 1}],
            "tractors": [],
            "workers": [],
        }
        state = GameState(data)
        assert state.get_next_field_to_buy() == 2

        data = {
            "fields": [
                {"number": 1},
                {"number": 2},
                {"number": 3},
                {"number": 4},
                {"number": 5},
            ],
            "tractors": [],
            "workers": [],
        }
        state = GameState(data)
        assert state.get_next_field_to_buy() is None

    def test_get_field(self) -> None:
        """Test de récupération d'un champ."""
        data = {
            "fields": [{"number": 1}, {"number": 2}],
            "tractors": [],
            "workers": [],
        }
        state = GameState(data)
        field = state.get_field(1)
        assert field is not None
        assert field.number == 1

        field = state.get_field(99)
        assert field is None

    def test_get_worker(self) -> None:
        """Test de récupération d'un ouvrier."""
        data = {
            "fields": [],
            "tractors": [],
            "workers": [{"number": 1}, {"number": 2}],
        }
        state = GameState(data)
        worker = state.get_worker(1)
        assert worker is not None
        assert worker.number == 1

        worker = state.get_worker(99)
        assert worker is None

    def test_get_tractor(self) -> None:
        """Test de récupération d'un tracteur."""
        data = {
            "fields": [],
            "tractors": [{"number": 1}, {"number": 2}],
            "workers": [],
        }
        state = GameState(data)
        tractor = state.get_tractor(1)
        assert tractor is not None
        assert tractor.number == 1

        tractor = state.get_tractor(99)
        assert tractor is None

    def test_get_fields_needing_watering(self) -> None:
        """Test de récupération des champs nécessitant un arrosage."""
        data = {
            "fields": [
                {"number": 1, "water_needed": 5},
                {"number": 2, "water_needed": 0},
                {"number": 3, "water_needed": 3},
            ],
            "tractors": [],
            "workers": [],
        }
        state = GameState(data)
        fields = state.get_fields_needing_watering()
        assert len(fields) == 2
        assert fields[0].number in {1, 3}
        assert fields[1].number in {1, 3}

    def test_get_harvestable_fields(self) -> None:
        """Test de récupération des champs récoltables."""
        data = {
            "fields": [
                {"number": 1, "harvestable": True, "harvest_in_progress": False},
                {"number": 2, "harvestable": True, "harvest_in_progress": True},
                {"number": 3, "harvestable": False, "harvest_in_progress": False},
            ],
            "tractors": [],
            "workers": [],
        }
        state = GameState(data)
        fields = state.get_harvestable_fields()
        assert len(fields) == 1
        assert fields[0].number == 1

    def test_get_empty_fields(self) -> None:
        """Test de récupération des champs vides."""
        data = {
            "fields": [
                {"number": 1, "vegetable": None},
                {"number": 2, "vegetable": "PATATE"},
                {"number": 3, "vegetable": None},
            ],
            "tractors": [],
            "workers": [],
        }
        state = GameState(data)
        fields = state.get_empty_fields()
        assert len(fields) == 2
        assert fields[0].number in {1, 3}
        assert fields[1].number in {1, 3}

    def test_get_available_workers(self) -> None:
        """Test de récupération des ouvriers disponibles."""
        data = {
            "fields": [],
            "tractors": [],
            "workers": [
                {"number": 1, "tractor": None},
                {"number": 2, "tractor": 1},
                {"number": 3, "tractor": None},
            ],
        }
        state = GameState(data)
        workers = state.get_available_workers()
        assert len(workers) == 2
        assert workers[0].number in {1, 3}
        assert workers[1].number in {1, 3}

    def test_get_available_tractors(self) -> None:
        """Test de récupération des tracteurs disponibles."""
        data = {
            "fields": [],
            "tractors": [
                {"number": 1, "worker": None},
                {"number": 2, "worker": 1},
                {"number": 3, "worker": None},
            ],
            "workers": [],
        }
        state = GameState(data)
        tractors = state.get_available_tractors()
        assert len(tractors) == 2
        assert tractors[0].number in {1, 3}
        assert tractors[1].number in {1, 3}
