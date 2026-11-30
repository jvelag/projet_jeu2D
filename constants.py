WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

CAR_ACCELERATION = 0.05
CAR_BRAKING = 0.08
CAR_MAX_REVERSE_SPEED  = 1.5

CAR_MAX_STEERING_ANGLE = 35   # angle maximal des roues, en degrés
CAR_STEERING_SPEED = 2.0      # de combien l'angle des roues change par image(2 degrés par image)
CAR_STEERING_RETURN_SPEED = 3.0   # vitesse de retour des roues au centre, en degrés par image
CAR_AIR_FRICTION = 0.01   # part de la vitesse perdue à chaque image
CAR_GRIP = 0.01  # part de l'écart d'alignement rattrapée à chaque image (0 = glisse toujours, 1 = jamais de dérapage)
CAR_DRIFT_THRESHOLD = 3.0   # écart nez/vitesse (en degrés) au-delà duquel la voiture dérape
CAR_DRIFT_FRICTION = 0.03   # part de la vitesse perdue à chaque image en dérapage
CAR_TRACTION = 1.0   # coefficient multiplicateur de l'accélération et du freinage

CAR_WIDTH = 30
CAR_HEIGHT = 50


class GameState:
    MENU = "menu"
    CIRCUIT_SELECT = "circuit_select"
    RACING = "racing"


# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
