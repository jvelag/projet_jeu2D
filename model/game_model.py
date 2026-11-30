from constants import GameState, GRID_ROWS, GRID_COLS
from model.car import Car
from model.circuit import Circuit, CIRCUIT_SPECS
from model.road_tile import RoadTile
from model.circuit import Circuit, CIRCUIT_SPECS, TERRAIN_LETTERS

class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []
        self.selected_circuit: int = 0

    def select_next_circuit(self) -> None:
        self.selected_circuit = (self.selected_circuit + 1) % len(CIRCUIT_SPECS)

    def select_previous_circuit(self) -> None:
        self.selected_circuit = (self.selected_circuit - 1) % len(CIRCUIT_SPECS)

    def load_circuit(self) -> None:
        layout = CIRCUIT_SPECS[self.selected_circuit]["layout"]
        grid = [[RoadTile(col=col_idx, row=row_idx,
                          terrain=TERRAIN_LETTERS[letter])
                 for col_idx, letter in enumerate(line)]
                for row_idx, line in enumerate(layout)]
        self.circuit = Circuit(grid=grid)
        self.spawn_car()

    def spawn_car(self) -> None:
        self.cars = [Car(7, 1, color=(255, 0, 0)),
                     Car(8, 1, color=(0, 100, 255))]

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
