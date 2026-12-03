from model.road_tile import RoadTile
from constants import TILE_SIZE
from model.terrain import Road, Grass, Dirt, Ice, Void

# Lettre utilisée dans les plans de circuit -> classe de terrain correspondante.
TERRAIN_LETTERS = {"R": Road, "G": Grass, "D": Dirt, "I": Ice, "V": Void}

# Liste des circuits : nom, couleur du menu, nombre de tours
# et plan ("layout") de 12 lignes de 16 lettres (voir le README pour la légende).

CIRCUIT_SPECS = [
    {"name": "Facile", "color": (60, 170, 80), "laps": 3, "layout": [
        "GGGGGGGGGGGGGGGG",
        "GRR>RPRRRRRGGGGG",
        "GRRRRpRRRRRGGGGG",
        "GRRGGGGGGRRRPRRG",
        "GLLGGGGGGRRRpRRG",
        "GRRGGGGGGGGGGIIG",
        "G12GGGGGGGGGGIIG",
        "GRRGGGGGGGGGGCcG",
        "GRRGGGGGGGGGGRRG",
        "GRRRRRPRRR<RDDRG",
        "GRRRRRpRRRRRDDRG",
        "GGGGGGGGGGGGGGGG",
    ]},
    {"name": "Moyen", "color": (230, 190, 50), "laps": 3, "layout": [
        "DDDDDDDDDDDDDDDD",
        "DRRRPRR>RRRRRRRD",
        "DRRRpRRRRRRRRRRD",
        "DRRVVVVVVVVVVRRD",
        "DLLVVVVVVVVVVCcD",
        "DRRVVVRRRRRRRRRD",
        "D12VVVRRRRRRRRRD",
        "DRRVVVCcVVVVVVVD",
        "DRRVVVIIVVVVVVVD",
        "DRRRPRRRVVVVVVVD",
        "DRRRpRRRVVVVVVVD",
        "DDDDDDDDDDDDDDDD",
    ]},
    {"name": "Difficile", "color": (225, 120, 40), "laps": 3, "layout": [
        "GGGGGGGGGGGGGGGG",
        "GRRPRR>RRDRRRRRG",
        "GRRpRVRRRRRIRRRG",
        "GRRVVVVVVVVVVRIG",
        "GLLVVRRRPRRVVIIG",
        "G12VVRDRp<RVVRRG",
        "GRRVVRRVVRRVVCcG",
        "GIRVVIRVVRDVVRRG",
        "GRDVVIIVVRRVVRRG",
        "GRRRRPRVVRRR<RRG",
        "GRBRRpRVVRDRVRRG",
        "GGGGGGGGGGGGGGGG",
    ]},
    {"name": "Expert", "color": (200, 50, 50), "laps": 3, "layout": [
        "VVVVVVVVVVVVVVVV",
        "VRRPR>RRRIIRRRRV",
        "VRRpRVRRRRRRVRRV",
        "VRRVVVVVVVVVVIRV",
        "VLLVVRRRPRRRRIRV",
        "V12VVRvRpRRDRRRV",
        "VRRVVRRVVVVVVVVV",
        "VIRVVRDVVVVVVVVV",
        "VRDVVIRRPRRR>RRV",
        "VRRVVVVVVRVVVRRV",
        "VRRRR<RRRRRRRRRV",
        "VVVVVVVVVVVVVVVV",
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