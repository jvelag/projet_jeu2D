from constants import GameState, GRID_ROWS, GRID_COLS
from model.car import Car
from model.circuit import Circuit, CIRCUIT_SPECS
from model.road_tile import RoadTile
from model.circuit import Circuit, CIRCUIT_SPECS, TERRAIN_LETTERS
from model.block import StartBlock, Checkpoint, FinishLine, Boost
from model.race_coordinator import RaceCoordinator
from model.terrain import Road

class GameModel:

    def __init__(self):
        self.race: RaceCoordinator | None = None
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []
        self.selected_circuit: int = 0

    def select_next_circuit(self) -> None:
        self.selected_circuit = (self.selected_circuit + 1) % len(CIRCUIT_SPECS)

    def select_previous_circuit(self) -> None:
        self.selected_circuit = (self.selected_circuit - 1) % len(CIRCUIT_SPECS)

    def load_circuit(self) -> None:
        """Construit la grille depuis les lettres du circuit choisi, puis lance la course."""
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
                elif letter == "C":
                    last_checkpoint = checkpoint_count
                    block = Checkpoint(last_checkpoint)
                    checkpoint_count += 1
                elif letter == "c":
                    block = Checkpoint(last_checkpoint)
                elif letter == "L":
                    block = FinishLine()
                elif letter == "B":
                    block = Boost()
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
