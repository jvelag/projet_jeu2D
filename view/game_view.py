import pygame
import random
import math
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState
)
from model.game_model import GameModel
from model.circuit import CIRCUIT_SPECS, TERRAIN_LETTERS


class GameView:
    """Vue pygame : dessine les menus, le circuit, les voitures et l'affichage de course.

    Tout est dessiné sur une image fixe de WINDOW_WIDTH x WINDOW_HEIGHT, qui est
    ensuite agrandie dans la fenêtre (redimensionnable) sans être déformée.
    """

    # Couleur de chaque lettre de bloc dans la miniature du circuit.
    BLOCK_PREVIEW_COLORS = {
        "L": (255, 255, 255), "C": (255, 210, 0), "c": (255, 210, 0),
        "B": (255, 140, 0), "1": (230, 40, 40), "2": (40, 110, 255),
    }

    def __init__(self, screen: pygame.Surface):
        """Prépare l'image de dessin, les polices et le fond, créés une seule fois."""
        self.window = screen
        self.screen = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.font = pygame.font.SysFont("Arial", 24)
        self.small_font = pygame.font.SysFont("Arial", 18)
        self.title_font = pygame.font.SysFont("Arial", 84, bold=True)
        self.button_font = pygame.font.SysFont("Arial", 30, bold=True)
        self.hud_big_font = pygame.font.SysFont("Arial", 34, bold=True)
        self.player_colors = [(230, 40, 40), (40, 110, 255)]
        self.background = self._build_background()
        self.menu_time = 0.0
        self.speed_lines = [
            [random.randint(0, WINDOW_WIDTH), random.randint(0, WINDOW_HEIGHT),
             random.randint(40, 140), random.uniform(14, 34)]
            for _ in range(45)
        ]
        self.overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 20, 170))

    def _build_background(self) -> pygame.Surface:
        """Crée un fond dégradé vertical, du bleu nuit au violet sombre."""
        bg = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        for y in range(WINDOW_HEIGHT):
            t = y / WINDOW_HEIGHT
            color = (int(15 + 45 * t), int(15 + 15 * t), int(45 + 60 * t))
            pygame.draw.line(bg, color, (0, y), (WINDOW_WIDTH, y))
        return bg

    def draw(self, model: GameModel, countdown_text=None, race_time=0) -> None:
        """Dessine l'écran qui correspond à l'état du jeu, puis l'affiche dans la fenêtre."""
        self.screen.blit(self.background, (0, 0))
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.CIRCUIT_SELECT:
            self._draw_circuit_select(model)
        elif model.state == GameState.RACING:
            self._draw_racing(model)
            self._draw_timer(race_time)
            if countdown_text:
                self._draw_countdown(countdown_text)
        self._present()

    def _draw_countdown(self, text):
        """Affiche le compte à rebours au centre de l'écran."""
        font = pygame.font.Font(None, 120)
        countdown_surface = font.render(text, True, (255, 255, 255))
        x = (self.screen.get_width() - countdown_surface.get_width()) // 2
        y = (self.screen.get_height() - countdown_surface.get_height()) // 2
        self.screen.blit(countdown_surface, (x, y))

    def _present(self) -> None:
        """Agrandit l'image fixe dans la fenêtre, sans la déformer, puis l'affiche."""
        win_w, win_h = self.window.get_size()
        scale = min(win_w / WINDOW_WIDTH, win_h / WINDOW_HEIGHT)
        size = (max(1, int(WINDOW_WIDTH * scale)), max(1, int(WINDOW_HEIGHT * scale)))
        scaled = pygame.transform.smoothscale(self.screen, size)
        self.window.fill((15, 15, 45))
        self.window.blit(scaled, ((win_w - size[0]) // 2, (win_h - size[1]) // 2))
        pygame.display.flip()

    def _draw_preview(self, layout: list, x: int, y: int, size: int = 9) -> None:
        """Dessine une miniature du circuit : une petite case colorée par lettre."""
        for row_idx, line in enumerate(layout):
            for col_idx, letter in enumerate(line):
                if letter in TERRAIN_LETTERS:
                    color = TERRAIN_LETTERS[letter].color
                elif letter in self.BLOCK_PREVIEW_COLORS:
                    color = self.BLOCK_PREVIEW_COLORS[letter]
                else:
                    color = TERRAIN_LETTERS["R"].color
                pygame.draw.rect(self.screen, color,
                                 (x + col_idx * size, y + row_idx * size, size, size))
        width, height = len(layout[0]) * size, len(layout) * size
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                         (x, y, width, height), 2)

    def _draw_circuit_select(self, model: GameModel) -> None:
        """Dessine une carte par circuit (aperçu, nom, tours), 
        à la taille adaptée au nombre de circuits."""
        self._draw_menu_scene()
        self.screen.blit(self.overlay, (0, 0))
        cx = WINDOW_WIDTH // 2
        self._draw_text_shadow("CHOISIS TON CIRCUIT", self.button_font,
                               COLOR_ACCENT, (cx, 55))
        count, gap, top = len(CIRCUIT_SPECS), 10, 100
        card_h = min(130, (WINDOW_HEIGHT - top - 60 - gap * (count - 1)) // count)
        size = max(4, (card_h - 20) // 12)
        for i, spec in enumerate(CIRCUIT_SPECS):
            selected = i == model.selected_circuit
            rect = pygame.Rect(cx - 300, top + i * (card_h + gap), 600, card_h)
            fill = (50, 50, 90) if selected else COLOR_PANEL
            border = COLOR_ACCENT if selected else COLOR_PANEL_BORDER
            pygame.draw.rect(self.screen, fill, rect, border_radius=14)
            pygame.draw.rect(self.screen, border, rect, 3, border_radius=14)

            self._draw_preview(spec["layout"], rect.x + 15,
                               rect.y + (card_h - 12 * size) // 2, size)
            text_x = rect.x + 15 + 16 * size + 25
            name_color = COLOR_ACCENT if selected else COLOR_TEXT
            name = self.button_font.render(spec["name"], True, name_color)
            self.screen.blit(name, (text_x, rect.centery - 34))
            laps = self.font.render(f"{spec.get('laps', 3)} tours", True, COLOR_TEXT)
            self.screen.blit(laps, (text_x, rect.centery + 6))
        hint = self.small_font.render(
            "↑ ↓ : choisir    Entrée : jouer    Échap : retour", True, COLOR_TEXT)
        self.screen.blit(hint, hint.get_rect(center=(cx, WINDOW_HEIGHT - 30)))

    def _draw_text_shadow(self, text: str, font, color, center) -> None:
        """Écrit un texte centré avec une ombre portée."""
        shadow = font.render(text, True, (0, 0, 0))
        self.screen.blit(shadow, shadow.get_rect(center=(center[0] + 4, center[1] + 4)))
        surf = font.render(text, True, color)
        self.screen.blit(surf, surf.get_rect(center=center))

    def _draw_button(self, label: str, rect: pygame.Rect, highlighted: bool) -> None:
        """Dessine un bouton arrondi, mis en valeur s'il est actif."""
        fill = (50, 50, 90) if highlighted else COLOR_PANEL
        border = COLOR_ACCENT if highlighted else COLOR_PANEL_BORDER
        pygame.draw.rect(self.screen, fill, rect, border_radius=14)
        pygame.draw.rect(self.screen, border, rect, 3, border_radius=14)
        text = self.button_font.render(label, True,
                                       COLOR_ACCENT if highlighted else COLOR_TEXT)
        self.screen.blit(text, text.get_rect(center=rect.center))

    def _draw_menu(self, model: GameModel) -> None:
        """Dessine le menu principal : décor animé, titre, boutons et rappel des touches."""
        width, height = self.screen.get_size()
        cx = width // 2

        self._draw_menu_scene()

        self._draw_text_shadow(
            "KART RACER", self.title_font, COLOR_ACCENT,
            (cx, int(height * 0.22))
        )
        sub = self.font.render(
            "Course de voitures 2D à deux joueurs", True, COLOR_TEXT
        )
        self.screen.blit(sub, sub.get_rect(center=(cx, int(height * 0.32))))

        self._draw_button(
            "JOUER  (Entrée)",
            pygame.Rect(cx - 190, int(height * 0.43), 380, 64),
            True
        )
        self._draw_button(
            "QUITTER  (Échap)",
            pygame.Rect(cx - 190, int(height * 0.55), 380, 64),
            False
        )

        p1 = self.small_font.render(
            "Joueur 1 : Z Q S D (ou W A)", True, (255, 120, 120)
        )
        p2 = self.small_font.render(
            "Joueur 2 : flèches", True, (120, 170, 255)
        )
        self.screen.blit(p1, p1.get_rect(center=(cx, int(height * 0.82))))
        self.screen.blit(p2, p2.get_rect(center=(cx, int(height * 0.86))))

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine le circuit, les blocs, les voitures, le HUD et le vainqueur."""
        if model.circuit is None:
            return
        screen_width, screen_height = self.screen.get_size()
        tile_size = min(
            screen_width // model.circuit.cols,
            screen_height // model.circuit.rows
        )
        scale = tile_size / TILE_SIZE
        offset_x = (screen_width - model.circuit.cols * tile_size) // 2
        offset_y = (screen_height - model.circuit.rows * tile_size) // 2
        # Dessin du circuit
        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(tile_size)
                self.screen.blit(
                    sprite,
                    (offset_x + col_idx * tile_size,
                     offset_y + row_idx * tile_size)
                )

        self._draw_blocks(model.circuit, tile_size, offset_x, offset_y)

        # Dessin des voitures avec la même mise à l'échelle
        for car in model.cars:
            surf, _ = car.get_rotated_sprite()
            new_size = (
                max(1, int(surf.get_width() * scale)),
                max(1, int(surf.get_height() * scale))
            )
            surf = pygame.transform.scale(surf, new_size)
            center = (
                offset_x + int(car.x * scale),
                offset_y + int(car.y * scale)
            )
            self.screen.blit(surf, surf.get_rect(center=center))

        # HUD et vainqueur, si la course existe
        race = model.race
        if race is not None:
            self._draw_hud(race)
            if race.is_finished():
                self._draw_winner(race)

    def _draw_blocks(self, circuit, tile_size, offset_x, offset_y) -> None:
        """Dessine les blocs en tenant compte de leur orientation."""
        for row_idx, row in enumerate(circuit.grid):
            for col_idx, tile in enumerate(row):
                block = tile.block

                if block is None:
                    continue

                x = offset_x + col_idx * tile_size
                y = offset_y + row_idx * tile_size

                rect = pygame.Rect(x, y, tile_size, tile_size)

                if block.symbol in "LBC":
                    # Création d'une surface transparente
                    surface = pygame.Surface(
                        (tile_size, tile_size), pygame.SRCALPHA
                    )

                    # Sauvegarde de la surface principale
                    original_screen = self.screen
                    self.screen = surface

                    local_rect = surface.get_rect()

                    # Dessin du bloc
                    if block.symbol == "L":
                        self._draw_finish_line(local_rect)

                    elif block.symbol == "B":
                        self._draw_boost(local_rect)

                    elif block.symbol == "C":
                        self._draw_checkpoint(local_rect)

                    # Restauration de la surface principale
                    self.screen = original_screen

                    # Rotation du bloc
                    surface = pygame.transform.rotate(surface, block.angle)

                    self.screen.blit(
                        surface, surface.get_rect(center=rect.center)
                    )

                else:
                    text = self.font.render(block.symbol, True, COLOR_ACCENT)
                    self.screen.blit(text, text.get_rect(center=rect.center))

    def _draw_finish_line(self, rect):
        """Dessine la ligne d'arrivée sous forme de damier."""
        size = rect.width // 8
        for row in range(3):
            for col in range(8):
                if (row + col) % 2 == 0:
                    color = (255, 255, 255)
                else:
                    color = (20, 20, 20)
                x = rect.x + col * size
                y = rect.centery - 3 * size // 2 + row * size
                pygame.draw.rect(self.screen, color, (x, y, size, size))

    def _draw_boost(self, rect):
        """Dessine un bloc de boost avec trois flèches."""
        panel = rect.inflate(-10, -10)
        pygame.draw.rect(self.screen, (180, 110, 20), panel, border_radius=5)
        pygame.draw.rect(self.screen, (255, 180, 40), panel, 2, border_radius=5)
        x = rect.centerx
        size = rect.width
        for i in range(3):
            y = rect.y + int(size * (0.25 + i * 0.20))
            points = [
                (x - size // 4, y + size // 8),
                (x, y - size // 16),
                (x + size // 4, y + size // 8)
            ]
            pygame.draw.lines(self.screen, (255, 230, 70), False, points, 4)

    def _draw_checkpoint(self, rect):
        """Dessine un point de passage avec un symbole de validation."""
        x, y = rect.center
        size = rect.width
        """Bande bleue"""
        band = pygame.Rect(
            rect.x, y - size // 6,
            size, size // 3
        )
        pygame.draw.rect(self.screen, (36, 109, 145), band)
        pygame.draw.rect(self.screen, (96, 217, 255), band, 2)
        """Cercle central"""
        pygame.draw.circle(self.screen, (36, 109, 145), (x, y), size // 6)
        pygame.draw.circle(self.screen, (96, 217, 255), (x, y), size // 6, 2)
        """Symbole de validation"""
        points = [
            (x - size // 12, y),
            (x - size // 32, y + size // 16),
            (x + size // 10, y - size // 12)
        ]
        pygame.draw.lines(self.screen, (255, 255, 255), False, points, 3)

    def _draw_hud(self, race) -> None:
        """Affiche un panneau par joueur : tours, progression, état de dérapage."""
        width, height, margin = 300, 96, 12
        for i, car in enumerate(race.cars):
            x = margin if i == 0 else WINDOW_WIDTH - width - margin
            rect = pygame.Rect(x, margin, width, height)
            color = self.player_colors[i]

            # Fond semi-transparent
            panel = pygame.Surface(rect.size, pygame.SRCALPHA)
            pygame.draw.rect(panel, (0, 0, 20, 185), panel.get_rect(), border_radius=12)
            self.screen.blit(panel, rect)
            pygame.draw.rect(self.screen, color, rect, 3, border_radius=12)

            # Pastille de couleur et nom du joueur
            pygame.draw.circle(self.screen, color, (rect.x + 24, rect.y + 24), 10)
            name = self.font.render(f"Joueur {i + 1}", True, COLOR_TEXT)
            self.screen.blit(name, (rect.x + 44, rect.y + 10))

            # Tours en grand, à droite
            laps = self.hud_big_font.render(
                f"{min(race.laps_of(car) + 1, race.laps_to_win)}/{race.laps_to_win}",
                True, COLOR_ACCENT)
            self.screen.blit(laps, laps.get_rect(topright=(rect.right - 14, rect.y + 6)))
            tour_label = self.small_font.render("TOUR", True, COLOR_TEXT)
            self.screen.blit(tour_label,
                             tour_label.get_rect(topright=(rect.right - 14, rect.y + 44)))

            # Barre de progression des points de passage
            total = max(race.checkpoint_count, 1)
            done = len(race.checkpoints_passed[car])
            bar = pygame.Rect(rect.x + 14, rect.y + 52, 180, 12)
            pygame.draw.rect(self.screen, (50, 50, 70), bar, border_radius=6)
            if done:
                fill = bar.copy()
                fill.width = int(bar.width * done / total)
                pygame.draw.rect(self.screen, color, fill, border_radius=6)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, bar, 1, border_radius=6)
            cp = self.small_font.render(f"Points de passage {done}/{race.checkpoint_count}",
                                        True, COLOR_TEXT)
            self.screen.blit(cp, (rect.x + 14, rect.y + 70))

            # Indicateur de dérapage
            if car.is_drifting:
                tag = self.small_font.render("DÉRAPAGE", True, (255, 140, 0))
                self.screen.blit(tag, (rect.x + 14, rect.y + 34))

    def _draw_winner(self, race) -> None:
        """Affiche le message de fin de course avec le vainqueur."""
        number = race.cars.index(race.winner) + 1
        rect = pygame.Rect(0, 0, 520, 120)
        rect.center = (WINDOW_WIDTH // 2, 300)
        pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
        pygame.draw.rect(self.screen, COLOR_ACCENT, rect, 4, border_radius=8)
        title = self.font.render(f"Le joueur {number} gagne !", True, COLOR_ACCENT)
        hint = self.font.render("Échap : retour au menu", True, COLOR_TEXT)
        self.screen.blit(title, title.get_rect(center=(rect.centerx, rect.centery - 18)))
        self.screen.blit(hint, hint.get_rect(center=(rect.centerx, rect.centery + 22)))

    def _draw_menu_scene(self) -> None:
        """Dessine le décor animé : route en perspective, traits de vitesse, deux voitures."""
        self.menu_time += 1

        width, height = self.screen.get_size()
        cx = width // 2
        horizon = int(height * 0.43)

        # Ciel et sol
        pygame.draw.rect(self.screen, (25, 20, 60), (0, 0, width, horizon))
        pygame.draw.rect(self.screen, (20, 90, 50), (0, horizon, width, height - horizon))

        # Route en trapèze
        pygame.draw.polygon(self.screen, (55, 55, 65), [
            (cx - 60, horizon),
            (cx + 60, horizon),
            (cx + width * 0.5, height),
            (cx - width * 0.5, height)
        ])

        # Bandes centrales qui défilent
        for i in range(10):
            p = ((i / 10) + self.menu_time * 0.012) % 1.0
            y = horizon + (height - horizon) * (p ** 2)
            w = 3 + 14 * (p ** 2)
            h = 6 + 50 * (p ** 2)
            pygame.draw.rect(self.screen, (240, 240, 240), (cx - w / 2, y, w, h))

        # Traits de vitesse
        for line in self.speed_lines:
            line[1] += line[3]
            if line[1] > height:
                line[0] = random.randint(0, width)
                line[1] = -line[2]
            pygame.draw.line(self.screen, (200, 200, 255),
                             (line[0], line[1]), (line[0], line[1] + line[2]), 2)

        # Deux voitures vues de derrière, qui bougent légèrement
        sway = math.sin(self.menu_time * 0.05) * 14
        self._draw_rear_car(cx - 140 + sway, int(height * 0.73), (230, 40, 40))
        self._draw_rear_car(cx + 140 - sway, int(height * 0.76), (40, 110, 255))

    def _draw_rear_car(self, x: float, y: float, color: tuple) -> None:
        """Dessine une voiture vue de derrière (carrosserie, vitre, roues, feux)."""
        pygame.draw.rect(self.screen, (15, 15, 15), (x - 62, y + 28, 22, 34), border_radius=5)
        pygame.draw.rect(self.screen, (15, 15, 15), (x + 40, y + 28, 22, 34), border_radius=5)
        pygame.draw.rect(self.screen, color, (x - 55, y - 20, 110, 60), border_radius=14)
        pygame.draw.rect(self.screen, (170, 210, 240), (x - 38, y - 38, 76, 28), border_radius=8)
        pygame.draw.rect(self.screen, color, (x - 40, y - 42, 80, 12), border_radius=6)
        pygame.draw.rect(self.screen, (255, 40, 40), (x - 50, y + 4, 24, 10), border_radius=3)
        pygame.draw.rect(self.screen, (255, 40, 40), (x + 26, y + 4, 24, 10), border_radius=3)
    
    def _draw_timer(self, race_time):
        """Affiche le chronomètre de course en haut de l'écran."""
        minutes = int(race_time // 60)
        seconds = int(race_time % 60)
        centiseconds = int((race_time % 1) * 100)
        """Format du chronomètre"""
        timer = f"{minutes:02d}:{seconds:02d}.{centiseconds:02d}"
        """Fond du chronomètre"""
        rect = pygame.Rect(WINDOW_WIDTH // 2 - 110, 12, 220, 48)
        pygame.draw.rect(self.screen, (0, 0, 20), rect, border_radius=10)
        pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=10)
        """Affichage du temps"""
        text = self.font.render(timer, True, COLOR_TEXT)
        self.screen.blit(text, text.get_rect(center=rect.center))
