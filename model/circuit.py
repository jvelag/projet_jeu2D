from model.road_tile import RoadTile
from constants import TILE_SIZE
from model.terrain import Road, Grass, Dirt, Ice, Void

# Lettre utilisée dans les plans de circuit -> classe de terrain correspondante.
TERRAIN_LETTERS = {"R": Road, "G": Grass, "D": Dirt, "I": Ice, "V": Void}

# Liste des circuits : nom, couleur du menu, nombre de tours
# et plan ("layout") de 12 lignes de 16 lettres (voir le README pour la légende).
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
    {"name": "Forêt", "color": (50, 110, 60), "laps": 3, "layout": [
        "GGGGGGGGGGGGGGGG",
        "GDDRRRRCRRRRRRRG",
        "GRRRBRRRcRRRRRRG",
        "GDRGGGGGGGGGGIIG",
        "GDRGGGGGGGGGGIIG",
        "GLLGGGGGGGGGGRRG",
        "GRRGGGGGGGGGGCcG",
        "G12GGGGGGGGGGBRG",
        "GRRGGGGGGGGGGRRG",
        "GRRRDDRRCRRRRRRG",
        "GRRRDDRRcRRRRRRG",
        "GGGGGGGGGGGGGGGG",
    ]},
]


class Circuit:
    """Représente un circuit sous forme de grille 2D.

    Chaque case de la grille correspond à un terrain ou à un bloc.
    La classe permet de récupérer une case à partir de ses coordonnées
    et de connaître les dimensions du circuit.
    """

    def __init__(self, grid: list[list[RoadTile]]):
        """Mémorise la grille et calcule son nombre de lignes et de colonnes."""
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """Renvoie la case (col, row), ou None si elle est hors de la grille."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """Renvoie la case située sous le pixel (px, py), ou None hors de la grille."""
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """Renvoie la largeur du circuit en pixels."""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Renvoie la hauteur du circuit en pixels."""
        return self.rows * TILE_SIZE