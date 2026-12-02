import pygame
from constants import TILE_SIZE
from model.terrain import Terrain, Road


class RoadTile:
    """Case de la grille d'un circuit : un terrain et, éventuellement, un bloc posé dessus."""

    def __init__(self, col: int, row: int, terrain: Terrain = Road, block=None):
        """Crée une case.

        Args:
            col: numéro de colonne dans la grille.
            row: numéro de ligne dans la grille.
            terrain: classe de terrain du sol (route par défaut).
            block: bloc posé sur la case, ou None s'il n'y en a pas.
        """
        self.col = col
        self.row = row
        self.terrain = terrain
        self.block = block
        self.color = terrain.color
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Renvoie l'image carrée de la case, créée une seule fois puis réutilisée."""
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(self.color)
        pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        self.sprite = surface
        return self.sprite