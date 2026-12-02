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
    """Point de passage (noté « C ») : à franchir tous avant la ligne d'arrivée."""

    symbol = "C"

    def __init__(self, index: int):
        """Crée un point de passage.

        Args:
            index: numéro du point de passage dans le circuit (à partir de 0).
        """
        self.index = index


class FinishLine(Block):
    """Ligne d'arrivée (notée « L ») : elle compte un tour si tous les points de passage sont franchis."""

    symbol = "L"


class Boost(Block):
    """Bloc de boost (noté « B ») : donne un bonus d'accélération à la voiture."""

    symbol = "B"

    def __init__(self, bonus: float = BOOST_BONUS):
        """Crée un bloc de boost.

        Args:
            bonus: valeur du bonus d'accélération donné à la voiture.
        """
        self.bonus = bonus
