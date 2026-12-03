"""Blocs posés sur les cases du circuit : départ, points de passage, arrivée, boost."""

BOOST_BONUS = 3.0  # bonus d'accélération donné par un bloc de boost


class Block:
    """Bloc de base : un effet déclenché quand une voiture entre sur sa case.

    Attributes:
        symbol: texte affiché par la vue sur la case (voir figure 1 du sujet).
    """

    symbol = ""


class StartBlock(Block):
    """Position de départ d'un joueur (notée « 1 » ou « 2 » sur la figure 1)."""

    def __init__(self, player_index: int):
        """Crée un bloc de départ.

        Args:
            player_index: indice du joueur (0 pour le joueur 1, 1 pour le joueur 2).
        """
        self.player_index = player_index
        self.symbol = str(player_index + 1)


class Checkpoint(Block):
    """Point de passage à franchir avant la ligne d'arrivée."""

    symbol = "C"

    def __init__(self, index: int, angle: int = 0):
        """Initialise le numéro et l'orientation du checkpoint."""
        self.index = index
        self.angle = angle


class FinishLine(Block):
    """Ligne d'arrivée permettant de compter les tours."""

    symbol = "L"

    def __init__(self, angle: int = 0):
        """Initialise l'orientation de la ligne d'arrivée."""
        self.angle = angle

class Boost(Block):
    """Bloc donnant un bonus d'accélération à la voiture."""

    symbol = "B"

    def __init__(self, bonus: float = BOOST_BONUS, angle: int = 0):
        """Initialise le bonus et l'orientation du boost."""
        self.bonus = bonus
        self.angle = angle
