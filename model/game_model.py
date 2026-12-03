from constants import GameState
from model.car import Car
from model.circuit import Circuit, CIRCUIT_SPECS, TERRAIN_LETTERS
from model.road_tile import RoadTile
from model.block import StartBlock, Checkpoint, FinishLine, Boost
from model.race_coordinator import RaceCoordinator
from model.terrain import Road


class GameModel:
    """Modèle central : état du jeu, circuit choisi, voitures et suivi de la course."""

    def __init__(self):
        """Prépare un modèle au menu, sans circuit ni voiture."""
        self.race: RaceCoordinator | None = None
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []
        self.selected_circuit: int = 0

    def select_next_circuit(self) -> None:
        """Passe au circuit suivant de la liste (retour au premier après le dernier)."""
        self.selected_circuit = (self.selected_circuit + 1) % len(CIRCUIT_SPECS)

    def select_previous_circuit(self) -> None:
        """Passe au circuit précédent de la liste (retour au dernier avant le premier)."""
        self.selected_circuit = (self.selected_circuit - 1) % len(CIRCUIT_SPECS)

    def load_circuit(self) -> None:
        """Construit la grille depuis les lettres du circuit choisi."""
        layout = CIRCUIT_SPECS[self.selected_circuit]["layout"]
        grid = []
        starts = {}
        checkpoint_count = 0
        last_checkpoint = 0

        for row_idx, line in enumerate(layout):
            row = []

            for col_idx, letter in enumerate(line):
                terrain, block = Road, None

                if letter in TERRAIN_LETTERS:
                    terrain = TERRAIN_LETTERS[letter]

                elif letter in "12":
                    block = StartBlock(int(letter) - 1)
                    starts[block.player_index] = (col_idx, row_idx)

                # Checkpoints horizontaux ou verticaux
                elif letter in "CP":
                    last_checkpoint = checkpoint_count
                    angle = 90 if letter == "P" else 0
                    block = Checkpoint(last_checkpoint, angle)
                    checkpoint_count += 1

                elif letter in "cp":
                    angle = 90 if letter == "p" else 0
                    block = Checkpoint(last_checkpoint, angle)

                # Orientation de la ligne d'arrivée
                elif letter in "LF":
                    angle = 90 if letter == "F" else 0
                    block = FinishLine(angle)

                # Orientation des boosts
                elif letter in "B^>v<":
                    angles = {
                        "B": 0,
                        "^": 0,
                        ">": -90,
                        "v": 180,
                        "<": 90
                    }
                    block = Boost(angle=angles[letter])

                row.append(RoadTile(col_idx, row_idx, terrain, block))

            grid.append(row)

        self.circuit = Circuit(grid=grid)
        self.spawn_cars(starts)
        laps = CIRCUIT_SPECS[self.selected_circuit].get("laps", 3)
        self.race = RaceCoordinator(self.cars, checkpoint_count, laps)

    def spawn_cars(self, starts: dict) -> None:
        """Place les deux voitures sur leurs blocs de départ (ou en (7, 1) et (8, 1) par défaut)."""
        col1, row1 = starts.get(0, (7, 1))
        col2, row2 = starts.get(1, (8, 1))
        self.cars = [Car(col1, row1, color=(255, 0, 0)),
                     Car(col2, row2, color=(0, 100, 255))]

    def update(self) -> None:
        """Avance le jeu d'une image : terrain sous chaque voiture, déplacement, vide, course."""
        if self.state != GameState.RACING or self.circuit is None:
            return
        for car in self.cars:
            tile = self.circuit.get_tile_at_pixel(car.x, car.y)
            if tile is None or tile.terrain.is_void:
                car.respawn()
                continue
            car.apply_terrain(tile.terrain)
            car.update_position()
        if self.race is not None:
            self.race.update(self.circuit)