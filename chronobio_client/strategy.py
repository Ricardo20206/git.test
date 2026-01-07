"""Stratégie de jeu optimisée."""

from typing import List

from chronobio_client.actions import Actions
from chronobio_client.game_state import Field, GameState

# Légumes disponibles dans le jeu
VEGETABLES = ["PATATE", "POIREAU", "TOMATE", "OIGNON", "COURGETTE"]

# Coûts
FIELD_COST = 10000
TRACTOR_COST = 30000
WORKER_SALARY_FIRST_MONTH = 1000

# Constantes stratégiques
MIN_WORKERS = 3  # Nombre minimum d'ouvriers
TARGET_WORKERS = 5  # Nombre cible d'ouvriers
MIN_MONEY_RESERVE = 20000  # Réserve minimale d'argent
TARGET_FIELDS = 5  # Nombre de champs cibles


class Strategy:
    """Stratégie de jeu optimisée pour maximiser les profits."""

    def __init__(self) -> None:
        """Initialise la stratégie."""
        self.vegetable_rotation = 0  # Pour varier les légumes

    def get_actions(self, game_state: GameState) -> List[str]:
        """Génère les actions à effectuer pour ce tour."""
        actions: List[str] = []
        
        # Créer une copie de l'état pour tracker les ouvriers utilisés
        used_workers = set()
        used_fields = set()

        # 1. Acheter des champs si on a assez d'argent
        actions.extend(self._buy_fields(game_state))

        # 2. Employer des ouvriers si nécessaire
        actions.extend(self._employ_workers(game_state))

        # 3. Acheter un tracteur si nécessaire
        actions.extend(self._buy_tractors(game_state))

        # 4. Arroser les champs qui en ont besoin (priorité haute)
        new_actions, used_workers, used_fields = self._water_fields_safe(
            game_state, used_workers, used_fields
        )
        actions.extend(new_actions)

        # 5. Stocker les légumes récoltables dans l'usine (priorité haute)
        new_actions, used_workers, used_fields = self._store_vegetables_safe(
            game_state, used_workers, used_fields
        )
        actions.extend(new_actions)

        # 6. Semer sur les champs vides
        new_actions, used_workers, used_fields = self._sow_fields_safe(
            game_state, used_workers, used_fields
        )
        actions.extend(new_actions)

        # 7. Cuisiner des soupes
        new_actions, used_workers = self._cook_soups_safe(game_state, used_workers)
        actions.extend(new_actions)

        # 8. Vendre des légumes si nécessaire (dernière priorité)
        actions.extend(self._sell_vegetables(game_state))

        return actions

    def _buy_fields(self, game_state: GameState) -> List[str]:
        """Achete des champs si possible."""
        actions: List[str] = []
        owned_fields_count = len(game_state.fields)

        # Acheter des champs jusqu'à avoir 5 champs
        if (
            owned_fields_count < TARGET_FIELDS
            and game_state.money >= FIELD_COST + MIN_MONEY_RESERVE
        ):
            next_field = game_state.get_next_field_to_buy()
            if next_field is not None:
                actions.append(Actions.buy_field())

        return actions

    def _employ_workers(self, game_state: GameState) -> List[str]:
        """Embauche des ouvriers si nécessaire."""
        actions: List[str] = []
        workers_count = len(game_state.workers)

        # Embaucher des ouvriers jusqu'à atteindre le nombre cible
        if workers_count < TARGET_WORKERS:
            # Calculer le coût approximatif d'un ouvrier (premier mois)
            if game_state.money >= WORKER_SALARY_FIRST_MONTH + MIN_MONEY_RESERVE:
                actions.append(Actions.employ())

        return actions

    def _buy_tractors(self, game_state: GameState) -> List[str]:
        """Achète des tracteurs si nécessaire."""
        actions: List[str] = []
        tractors_count = len(game_state.tractors)
        fields_count = len(game_state.fields)

        # Acheter un tracteur si on a des champs mais pas de tracteur
        if (
            tractors_count < fields_count
            and game_state.money >= TRACTOR_COST + MIN_MONEY_RESERVE
            and tractors_count < 50  # Limite du jeu
        ):
            actions.append(Actions.buy_tractor())

        return actions

    def _sow_fields_safe(
        self, game_state: GameState, used_workers: set, used_fields: set
    ) -> tuple[List[str], set, set]:
        """Sème des légumes sur les champs vides (version sécurisée)."""
        actions: List[str] = []
        empty_fields = game_state.get_empty_fields()
        available_workers = [
            w for w in game_state.get_available_workers()
            if w.number not in used_workers
        ]

        if not empty_fields or not available_workers:
            return actions, used_workers, used_fields

        # Choisir un légume de manière cyclique pour diversifier
        vegetable = VEGETABLES[self.vegetable_rotation % len(VEGETABLES)]

        # Semer sur le premier champ vide disponible qui n'est pas utilisé
        for field in empty_fields:
            if field.number not in used_fields and available_workers:
                worker = available_workers[0]
                actions.append(Actions.sow(worker.number, vegetable, field.number))
                used_workers.add(worker.number)
                used_fields.add(field.number)
                self.vegetable_rotation += 1
                break

        return actions, used_workers, used_fields

    def _sow_fields(self, game_state: GameState) -> List[str]:
        """Sème des légumes sur les champs vides (ancienne méthode, conservée pour compatibilité)."""
        actions, _, _ = self._sow_fields_safe(game_state, set(), set())
        return actions

    def _water_fields_safe(
        self, game_state: GameState, used_workers: set, used_fields: set
    ) -> tuple[List[str], set, set]:
        """Arrose les champs qui en ont besoin (version sécurisée)."""
        actions: List[str] = []
        fields_needing_water = game_state.get_fields_needing_watering()
        available_workers = [
            w for w in game_state.get_available_workers()
            if w.number not in used_workers
        ]

        if not fields_needing_water or not available_workers:
            return actions, used_workers, used_fields

        # Arroser les champs dans l'ordre de priorité
        # (ceux qui ont le plus besoin d'eau en premier)
        fields_needing_water.sort(key=lambda f: f.water_needed, reverse=True)

        # Utiliser les ouvriers disponibles pour arroser
        for field in fields_needing_water:
            if field.number not in used_fields and available_workers:
                worker = available_workers.pop(0)
                actions.append(Actions.water(worker.number, field.number))
                used_workers.add(worker.number)
                used_fields.add(field.number)

        return actions, used_workers, used_fields

    def _water_fields(self, game_state: GameState) -> List[str]:
        """Arrose les champs qui en ont besoin (ancienne méthode, conservée pour compatibilité)."""
        actions, _, _ = self._water_fields_safe(game_state, set(), set())
        return actions

    def _store_vegetables_safe(
        self, game_state: GameState, used_workers: set, used_fields: set
    ) -> tuple[List[str], set, set]:
        """Stocke les légumes récoltables dans l'usine (version sécurisée)."""
        actions: List[str] = []
        harvestable_fields = game_state.get_harvestable_fields()
        available_workers = [
            w for w in game_state.get_available_workers()
            if w.number not in used_workers
        ]
        available_tractors = game_state.get_available_tractors()

        if not harvestable_fields or not available_workers:
            return actions, used_workers, used_fields

        # Si on a un tracteur disponible, l'utiliser pour stocker
        if available_tractors:
            tractor = available_tractors[0]
            for field in harvestable_fields:
                if field.number not in used_fields and available_workers:
                    worker = available_workers.pop(0)
                    actions.append(Actions.store(worker.number, field.number, tractor.number))
                    used_workers.add(worker.number)
                    used_fields.add(field.number)
                    break  # Une action de stockage à la fois

        return actions, used_workers, used_fields

    def _store_vegetables(self, game_state: GameState) -> List[str]:
        """Stocke les légumes récoltables dans l'usine (ancienne méthode, conservée pour compatibilité)."""
        actions, _, _ = self._store_vegetables_safe(game_state, set(), set())
        return actions

    def _cook_soups_safe(
        self, game_state: GameState, used_workers: set
    ) -> tuple[List[str], set]:
        """Cuisine des soupes si l'usine n'est pas arrêtée (version sécurisée)."""
        actions: List[str] = []

        # Ne pas cuisiner si l'usine est arrêtée
        if game_state.soup_factory_shutdown > 0:
            return actions, used_workers

        # Vérifier qu'on a des légumes en stock
        total_stock = sum(game_state.soup_factory_stock.values())
        if total_stock == 0:
            return actions, used_workers

        # Trouver un ouvrier disponible qui n'a pas été utilisé
        available_workers = [
            w for w in game_state.get_available_workers()
            if w.number not in used_workers
        ]
        if available_workers:
            worker = available_workers[0]
            actions.append(Actions.cook(worker.number))
            used_workers.add(worker.number)

        return actions, used_workers

    def _cook_soups(self, game_state: GameState) -> List[str]:
        """Cuisine des soupes si l'usine n'est pas arrêtée (ancienne méthode, conservée pour compatibilité)."""
        actions, _ = self._cook_soups_safe(game_state, set())
        return actions

    def _sell_vegetables(self, game_state: GameState) -> List[str]:
        """Vend des légumes si on a trop de stock d'un type."""
        actions: List[str] = []
        harvestable_fields = game_state.get_harvestable_fields()

        # Ne vendre que si on a vraiment trop de stock
        # La priorité est de stocker pour faire des soupes
        # On vend seulement si on manque de place ou d'argent
        max_stock_per_vegetable = 5000  # Seuil pour vendre

        for field in harvestable_fields:
            if field.vegetable:
                stock = game_state.soup_factory_stock.get(field.vegetable, 0)
                if stock > max_stock_per_vegetable:
                    actions.append(Actions.sell(0, field.number))
                    break  # Ne vendre qu'un champ à la fois

        return actions
