
class Terrain:
    """Classe de base représentant les propriétés communes aux terrains.

    Attributs communs à tous les terrains :
        name: nom affiché.
        color: couleur de la case (RGB).
        traction: facilité à accélérer et freiner (1.0 = maximale).
        grip: coefficient qui détermine à quelle vitesse la direction de la voiture s'aligne avec sa vitesse réelle pendant un dérapage.
        drift_threshold: écart nez/vitesse (en degrés) qui déclenche le dérapage.
        drift_friction: part de la vitesse perdue par image en dérapage.
        is_void: vrai si la voiture doit être téléportée en touchant ce terrain.
    """

    name: str
    color: tuple
    traction: float
    grip: float
    drift_threshold: float
    drift_friction: float
    is_void: bool = False


class Road(Terrain):
    """Route : bonne traction, dérape difficilement, gros frottement en dérapage."""
    name = "Route"
    color = (80, 80, 90)
    traction = 1.0
    grip = 0.08
    drift_threshold = 3.0
    drift_friction = 0.05


class Grass(Terrain):
    """Herbe : traction moyenne, dérape facilement, frottement important."""
    name = "Herbe"
    color = (80, 140, 80)
    traction = 0.6
    grip = 0.05
    drift_threshold = 1.5
    drift_friction = 0.04


class Dirt(Terrain):
    """Terre : traction moyenne, dérape très facilement, frottement intermédiaire."""
    name = "Terre"
    color = (140, 90, 50)
    traction = 0.5
    grip = 0.03
    drift_threshold = 1.0
    drift_friction = 0.025


class Ice(Terrain):
    """Glace : faible traction, dérape presque tout le temps, quasi aucun frottement."""
    name = "Glace"
    color = (170, 215, 235)
    traction = 0.25
    grip = 0.01
    drift_threshold = 0.3
    drift_friction = 0.002


class Void(Terrain):
    """Vide : la voiture est téléportée à son dernier point de passage."""
    name = "Vide"
    color = (10, 10, 15)
    traction = 0.0
    grip = 0.0
    drift_threshold = 0.0
    drift_friction = 0.0
    is_void = True