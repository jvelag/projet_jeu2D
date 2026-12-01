from model.road_tile import RoadTile
from constants import TILE_SIZE
from model.terrain import Road, Grass, Dirt, Ice, Void

TERRAIN_LETTERS = {"R": Road, "G": Grass, "D": Dirt, "I": Ice, "V": Void}

CIRCUIT_SPECS = [
    {"name": "Boucle", "color": (80, 80, 90), "laps": 3, "layout": [
        "GGGGGGGGGGGGGGGG",
        "GRRRRRRRCRRRRRRG",
        "GRRRBRRRcRRRRRRG",
        "GRRGGGGGGGGGGIIG",
        "GRRGGGGGGGGGGIIG",
        "GLLGGGGGGGGGGRRG",
        "GRRGGGGGGGGGGCcG",
        "G12GGGGGGGGGGRRG",
        "GRRGGGGGGGGGGRRG",
        "GRRRDDRRCRRRRRRG",
        "GRRRDDRRcRRRRRRG",
        "GGGGGGGGGGGGGGGG",
    ]},
    {"name": "Tests terrains", "color": (80, 140, 80), "layout": [
        "RRRRRRRRGGGGGGGG",
        "RRRRRRRRGGGGGGGG",
        "RRRRRRRRGGGGGGGG",
        "RRRRRRRRGGGGGGGG",
        "RRRRRRRRGGGGGGGG",
        "RRRRRRRRGGGGGGGG",
        "IIIIIIIIDDDDDDDD",
        "IIIIIIIIDDDDDDDD",
        "IIIIIIIIDDDDDDDD",
        "IIIIIIIIDDDDDDDD",
        "IIIIIIIIDDDDDDDD",
        "IIIIIIIIDDDDDDDD",
    ]},
    {"name": "Désert", "color": (190, 160, 90), "layout": [
        "DDDDDDDDDDDDDDDD",
        "DRRRRRRRRRRRRRRD",
        "DRDDDDDDDDDDDDRD",
        "DRDDDDDDDDDDDDRD",
        "DRDDDDDDDDDDDDRD",
        "DRDDDDDDDDDDDDRD",
        "DRDDDDDDDDDDDDRD",
        "DRDDDDDDDDDDDDRD",
        "DRDDDDDDDDDDDDRD",
        "DRDDDDDDDDDDDDRD",
        "DRRRRRRRRRRRRRRD",
        "DDDDDDDDDDDDDDDD",
    ]},
    {"name": "Glace", "color": (170, 215, 235), "layout": [
        "VVVVVVVVVVVVVVVV",
        "VIIIIIIIIIIIIIIV",
        "VIRRRRRRRRRRRRIV",
        "VIRVVVVVVVVVVRIV",
        "VIRVVVVVVVVVVRIV",
        "VIRVVVVVVVVVVRIV",
        "VIRVVVVVVVVVVRIV",
        "VIRVVVVVVVVVVRIV",
        "VIRVVVVVVVVVVRIV",
        "VIRRRRRRRRRRRRIV",
        "VIIIIIIIIIIIIIIV",
        "VVVVVVVVVVVVVVVV",
    ]},
]


class Circuit:

    def __init__(self,  grid: list[list[RoadTile]]):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        return self.rows * TILE_SIZE
