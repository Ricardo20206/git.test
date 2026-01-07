"""Gestion de l'état du jeu."""

from typing import Any, Dict, List, Optional


class Field:
    """Représente un champ."""

    def __init__(self, data: Dict[str, Any]) -> None:
        """Initialise un champ à partir des données JSON."""
        self.number: int = data.get("number", 0)
        self.vegetable: Optional[str] = data.get("vegetable")
        self.water_needed: int = data.get("water_needed", 0)
        self.watered: int = data.get("watered", 0)
        self.harvestable: bool = data.get("harvestable", False)
        self.harvest_in_progress: bool = data.get("harvest_in_progress", False)
        self.days_until_harvest: int = data.get("days_until_harvest", 0)

    def needs_watering(self) -> bool:
        """Vérifie si le champ nécessite de l'arrosage."""
        return self.water_needed > 0

    def is_ready_to_harvest(self) -> bool:
        """Vérifie si le champ est prêt à être récolté."""
        return self.harvestable and not self.harvest_in_progress


class Tractor:
    """Représente un tracteur."""

    def __init__(self, data: Dict[str, Any]) -> None:
        """Initialise un tracteur à partir des données JSON."""
        self.number: int = data.get("number", 0)
        self.location: int = data.get("location", 0)
        self.worker: Optional[int] = data.get("worker")


class Worker:
    """Représente un ouvrier."""

    def __init__(self, data: Dict[str, Any]) -> None:
        """Initialise un ouvrier à partir des données JSON."""
        self.number: int = data.get("number", 0)
        self.location: int = data.get("location", 0)
        self.tractor: Optional[int] = data.get("tractor")
        self.salary: int = data.get("salary", 0)


class GameState:
    """Gère l'état du jeu."""

    def __init__(self, data: Dict[str, Any]) -> None:
        """Initialise l'état du jeu à partir des données JSON."""
        self.day: int = data.get("day", 0)
        self.money: int = data.get("money", 0)
        self.blocked: bool = data.get("blocked", False)
        self.fields: List[Field] = [
            Field(field_data) for field_data in data.get("fields", [])
        ]
        self.tractors: List[Tractor] = [
            Tractor(tractor_data) for tractor_data in data.get("tractors", [])
        ]
        self.workers: List[Worker] = [
            Worker(worker_data) for worker_data in data.get("workers", [])
        ]
        self.soup_factory_stock: Dict[str, int] = data.get(
            "soup_factory_stock", {}
        )
        self.soup_factory_shutdown: int = data.get("soup_factory_shutdown", 0)
        self.loans: List[Dict[str, Any]] = data.get("loans", [])

    def get_field(self, field_number: int) -> Optional[Field]:
        """Récupère un champ par son numéro."""
        for field in self.fields:
            if field.number == field_number:
                return field
        return None

    def get_available_fields(self) -> List[int]:
        """Retourne la liste des champs disponibles (non achetés)."""
        owned_fields = {field.number for field in self.fields}
        all_fields = {1, 2, 3, 4, 5}
        return sorted(list(all_fields - owned_fields))

    def get_next_field_to_buy(self) -> Optional[int]:
        """Retourne le prochain champ à acheter."""
        available = self.get_available_fields()
        return available[0] if available else None

    def get_worker(self, worker_number: int) -> Optional[Worker]:
        """Récupère un ouvrier par son numéro."""
        for worker in self.workers:
            if worker.number == worker_number:
                return worker
        return None

    def get_tractor(self, tractor_number: int) -> Optional[Tractor]:
        """Récupère un tracteur par son numéro."""
        for tractor in self.tractors:
            if tractor.number == tractor_number:
                return tractor
        return None

    def get_fields_needing_watering(self) -> List[Field]:
        """Retourne la liste des champs nécessitant un arrosage."""
        return [field for field in self.fields if field.needs_watering()]

    def get_harvestable_fields(self) -> List[Field]:
        """Retourne la liste des champs prêts à être récoltés."""
        return [field for field in self.fields if field.is_ready_to_harvest()]

    def get_empty_fields(self) -> List[Field]:
        """Retourne la liste des champs vides (sans légume)."""
        return [field for field in self.fields if field.vegetable is None]

    def get_available_workers(self) -> List[Worker]:
        """Retourne la liste des ouvriers disponibles (pas sur un tracteur)."""
        return [worker for worker in self.workers if worker.tractor is None]

    def get_available_tractors(self) -> List[Tractor]:
        """Retourne la liste des tracteurs disponibles (sans ouvrier)."""
        return [tractor for tractor in self.tractors if tractor.worker is None]









