"""Suivi de la course : tours, points de passage franchis et vainqueur."""
from constants import TILE_SIZE
from model.block import Checkpoint, FinishLine, Boost


class RaceCoordinator:
    """Gère l'état de la course pour toutes les voitures.

    À chaque frame, le coordinateur regarde sur quelle case se trouve chaque voiture.
    Quand une voiture entre sur une case qui contient un bloc, il applique l'effet du bloc.

    Interface attendue des autres classes :
        - voiture : attributs `x` et `y` (position en pixels), et si possible
          `respawn_x` / `respawn_y` (mis à jour à chaque point de passage) ;
          méthode `boost(bonus)` optionnelle, appelée sur un bloc de boost ;
        - circuit : méthode `get_tile_at_pixel(x, y)` ;
        - case : attribut `block` (None s'il n'y a pas de bloc) et, pour un point de
          passage, les attributs `col` et `row`.
    """

    def __init__(self, cars: list, checkpoint_count: int, laps_to_win: int = 3):
        """Prépare le suivi de la course.

        Args:
            cars: liste des voitures (une par joueur, dans l'ordre : joueur 1 puis joueur 2).
            checkpoint_count: nombre de points de passage du circuit.
            laps_to_win: nombre de tours à effectuer pour gagner.
        """
        self.cars = list(cars)
        self.checkpoint_count = checkpoint_count
        self.laps_to_win = laps_to_win
        self.laps = {car: 0 for car in self.cars}
        self.checkpoints_passed = {car: set() for car in self.cars}
        self.winner = None
        self._last_tile = {car: None for car in self.cars}

    def update(self, circuit) -> None:
        """Met à jour la course pour une frame (à appeler une fois par frame, pendant la course).
        Un bloc n'agit qu'à l'entrée sur sa case : rester sur la même case ne compte pas deux fois.
        Args:
            circuit: le circuit, utilisé pour trouver la case sous chaque voiture.
        """
        if self.is_finished():
            return
        for car in self.cars:
            tile = circuit.get_tile_at_pixel(car.x, car.y)
            if tile is self._last_tile[car]:
                continue
            self._last_tile[car] = tile
            block = getattr(tile, "block", None)
            if block is not None:
                self.on_block_entered(car, block, tile)

    def on_block_entered(self, car, block, tile=None) -> None:
        """Applique l'effet d'un bloc quand une voiture entre sur sa case.

        Args:
            car: la voiture qui entre sur la case.
            block: le bloc de la case.
            tile: la case elle-même (sert à mémoriser le point de réapparition).
        """
        if isinstance(block, Checkpoint):
            self.checkpoints_passed[car].add(block.index)
            if tile is not None and hasattr(car, "respawn_x"):
                car.respawn_x = tile.col * TILE_SIZE + TILE_SIZE // 2
                car.respawn_y = tile.row * TILE_SIZE + TILE_SIZE // 2
                car.respawn_angle = car.angle
        elif isinstance(block, FinishLine):
            self._cross_finish_line(car)
        elif isinstance(block, Boost):
            boost = getattr(car, "boost", None)
            if boost is not None:
                boost(block.bonus)

    def _cross_finish_line(self, car) -> None:
        """Compte un tour si tous les points de passage ont été franchis, et désigne le vainqueur."""
        if len(self.checkpoints_passed[car]) < self.checkpoint_count:
            return
        self.laps[car] += 1
        self.checkpoints_passed[car].clear()
        if self.laps[car] >= self.laps_to_win and self.winner is None:
            self.winner = car

    def laps_of(self, car) -> int:
        """Retourne le nombre de tours terminés par la voiture."""
        return self.laps[car]

    def is_finished(self) -> bool:
        """Retourne True quand une voiture a terminé tous ses tours."""
        return self.winner is not None
