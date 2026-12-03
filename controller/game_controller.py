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
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU

    def handle_racing_key(self, key: int) -> None:
        """Course : Échap revient au choix du circuit."""
        if key == pygame.K_ESCAPE:
            self.model.state = GameState.CIRCUIT_SELECT

    def update(self) -> None:
        """Pendant la course, applique les touches de chaque joueur puis avance le modèle."""
        if self.model.state != GameState.RACING:
            return

        for player, car in enumerate(self.model.cars):
            self.apply_input(car, self.input_handler.get_inputs(player))
        self.model.update()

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
        self.view.draw(self.model)

    def quit(self) -> None:
        """Arrête la boucle, ferme pygame et quitte le programme."""
        self.running = False
        pygame.quit()
        sys.exit()