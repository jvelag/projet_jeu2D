import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler


class GameController:
    """Chef d'orchestre du jeu : boucle principale, événements clavier et lien modèle/vue."""

    def __init__(self):
        """Ouvre la fenêtre (redimensionnable) et crée le modèle, la vue et le lecteur de clavier."""
        self.screen = pygame.display.set_mode(
            (WINDOW_WIDTH, WINDOW_HEIGHT),
            pygame.RESIZABLE
        )
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True
        self.countdown_start = None
        """Initialisation du chronomètre de course"""
        self.race_start = None
        self.race_time = 0
        """Lance la musique du menu en boucle"""
        pygame.mixer.music.load("musiques/acceuil.mp3")
        pygame.mixer.music.play(-1)

    def run(self) -> None:
        """Boucle du jeu : événements, mise à jour, affichage, à FPS images par seconde."""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        """Traite les événements pygame : fermeture de la fenêtre et touches pressées."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:
        """Envoie la touche pressée au gestionnaire de l'écran actuel."""
        state = self.model.state

        if state == GameState.MENU:
            self.handle_menu_key(key)
        elif state == GameState.CIRCUIT_SELECT:
            self.handle_circuit_select_key(key)
        elif state == GameState.RACING:
            self.handle_racing_key(key)

    def handle_menu_key(self, key: int) -> None:
        """Menu principal : Entrée ouvre le choix du circuit, Échap quitte."""
        if key == pygame.K_RETURN:
            self.model.state = GameState.CIRCUIT_SELECT
        elif key == pygame.K_ESCAPE:
            self.quit()

    def handle_circuit_select_key(self, key: int) -> None:
        """Choix du circuit : haut/bas changent, Entrée lance la course, Échap revient."""
        if key == pygame.K_UP:
            self.model.select_previous_circuit()
        elif key == pygame.K_DOWN:
            self.model.select_next_circuit()
        elif key == pygame.K_RETURN:
            self.model.load_circuit()
            self.countdown_start = pygame.time.get_ticks()
            """Réinitialisation du chronomètre"""
            self.race_start = None
            self.race_time = 0
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU

    def handle_racing_key(self, key: int) -> None:
        """Course : Échap revient au choix du circuit."""
        if key == pygame.K_ESCAPE:
            self.model.state = GameState.CIRCUIT_SELECT
            self.countdown_start = None
            """Relance la musique d'acceuil"""
            pygame.mixer.music.load("musiques/acceuil.mp3")
            pygame.mixer.music.play(-1)

    def update(self) -> None:
        """Pendant la course, applique les touches de chaque joueur puis avance le modèle."""
        if self.model.state != GameState.RACING:
            return
        """Attend la fin du compte à rebours avant de démarrer les voitures"""
        if self.countdown_start is not None:
            elapsed = pygame.time.get_ticks() - self.countdown_start
            if elapsed < 3700:
                return
            self.countdown_start = None
            """Démarrage du chronomètre"""
            self.race_start = pygame.time.get_ticks()
            self.race_time = 0
            """Lance la musique de course"""
            pygame.mixer.music.load("musiques/course.mp3")
            pygame.mixer.music.play(-1)
        """Calcul du temps écoulé en secondes"""
        if self.race_start is not None:
            self.race_time = (pygame.time.get_ticks() - self.race_start) / 1000
        for player, car in enumerate(self.model.cars):
            self.apply_input(car, self.input_handler.get_inputs(player))
        self.model.update()
        """Arrête le chronomètre lorsque la course est terminée"""
        if self.model.race.is_finished():
            self.race_start = None

    def apply_input(self, car, player_input) -> None:
        """Traduit les actions d'un joueur en commandes de sa voiture.
        Args:
            car: voiture du joueur.
            player_input: dictionnaire des actions maintenues (accelerate, brake...).
        """
        if player_input['accelerate']:
            car.accelerate()
        if player_input['brake']:
            car.brake()
        if player_input['steer_left']:
            car.steer_left()
        elif player_input['steer_right']:
            car.steer_right()
        else:
            car.center_steering()

    def render(self) -> None:
        """Demande à la vue de dessiner l'état actuel du modèle."""
        countdown_text = None
        if self.countdown_start is not None:
            elapsed = pygame.time.get_ticks() - self.countdown_start
            if elapsed < 1000:
                countdown_text = "3"
            elif elapsed < 2000:
                countdown_text = "2"
            elif elapsed < 3000:
                countdown_text = "1"
            elif elapsed < 3700:
                countdown_text = "GO !"
        self.view.draw(self.model, countdown_text, self.race_time)

    def quit(self) -> None:
        """Arrête la boucle, ferme pygame et quitte le programme."""
        self.running = False
        pygame.quit()
        sys.exit()